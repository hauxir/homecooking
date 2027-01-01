#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["bleak"]
# ///
"""Bridge a Weber iGrill Mini to HTTP.

Holds the Bluetooth LE connection to the thermometer, polls the probe, and
serves the latest reading as JSON:

    GET /temperature   latest reading (503 until there is a fresh one)
    GET /history       readings kept in memory, oldest first
    GET /health        200 while the bridge has a fresh reading, else 503
    GET /status        always 200; connection state and last error

The iGrill accepts one Bluetooth connection at a time, so the Weber app on the
phone must be closed (or the phone's Bluetooth off) while this runs.

    ./igrill_server.py                      # http://127.0.0.1:8765
    ./igrill_server.py --host 0.0.0.0       # reachable from the LAN
    ./igrill_server.py --once               # no server: one reading as JSON, then exit
"""

import argparse
import asyncio
import json
import threading
import time
from collections import deque
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from bleak import BleakClient, BleakScanner

MINI_SERVICE = "63c70000-4a82-4261-95ff-92cf32477861"
APP_CHALLENGE = "64ac0002-4a4b-4b58-9f37-94d3c52ffdf7"
DEVICE_CHALLENGE = "64ac0003-4a4b-4b58-9f37-94d3c52ffdf7"
DEVICE_RESPONSE = "64ac0004-4a4b-4b58-9f37-94d3c52ffdf7"
TEMPERATURE_UNIT = "06ef0001-2e06-4b79-9e33-fce2c42805ec"
PROBE1_TEMPERATURE = "06ef0002-2e06-4b79-9e33-fce2c42805ec"
BATTERY_LEVEL = "00002a19-0000-1000-8000-00805f9b34fb"
PROBE_UNPLUGGED = 63536

lock = threading.Lock()
state = {"connected": False, "device": None, "error": "not connected yet", "reading": None}
history: deque = deque(maxlen=2000)
stale_after = 30.0


def log(msg):
    print(f"{datetime.now():%H:%M:%S} {msg}", flush=True)


def is_igrill(device, adv):
    name = adv.local_name or device.name or ""
    return name.startswith("iGrill") or MINI_SERVICE in [u.lower() for u in adv.service_uuids]


async def handshake(client):
    """Authenticate, then return True if the device reports in Fahrenheit."""
    # An all-zero challenge makes the device accept its own challenge echoed
    # back, so no key is needed.
    await client.write_gatt_char(APP_CHALLENGE, bytes(16), response=True)
    challenge = await client.read_gatt_char(DEVICE_CHALLENGE)
    await client.write_gatt_char(DEVICE_RESPONSE, challenge, response=True)
    return (await client.read_gatt_char(TEMPERATURE_UNIT))[0] == 0


async def read(client, in_fahrenheit):
    raw = int.from_bytes((await client.read_gatt_char(PROBE1_TEMPERATURE))[:2], "little")
    battery = (await client.read_gatt_char(BATTERY_LEVEL))[0]
    plugged = raw != PROBE_UNPLUGGED
    celsius = fahrenheit = None
    if plugged:
        celsius = round((raw - 32) * 5 / 9, 1) if in_fahrenheit else float(raw)
        fahrenheit = float(raw) if in_fahrenheit else round(raw * 9 / 5 + 32, 1)
    return {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "probe_connected": plugged,
        "celsius": celsius,
        "fahrenheit": fahrenheit,
        "battery_percent": battery,
    }


async def find():
    device = await BleakScanner.find_device_by_filter(is_igrill, timeout=15)
    if device is None:
        raise RuntimeError("no iGrill found: switch it on and close the Weber app on the phone")
    return device


async def read_once():
    async with BleakClient(await find()) as client:
        return await read(client, await handshake(client))


async def session(device, interval):
    async with BleakClient(device) as client:
        in_fahrenheit = await handshake(client)
        with lock:
            state.update(connected=True, device=device.name or device.address, error=None)
        log(f"connected to {device.name or device.address}")

        while client.is_connected:
            reading = await read(client, in_fahrenheit)
            with lock:
                state["reading"] = {**reading, "_monotonic": time.monotonic()}
                if reading["probe_connected"]:
                    history.append({"time": reading["time"], "celsius": reading["celsius"]})
            await asyncio.sleep(interval)


async def ble_loop(interval):
    while True:
        try:
            await session(await find(), interval)
            raise RuntimeError("thermometer disconnected")
        except Exception as exc:  # keep retrying whatever Bluetooth throws
            message = str(exc) or type(exc).__name__
            with lock:
                changed = state["error"] != message
                state.update(connected=False, error=message)
            if changed:
                log(message)
            await asyncio.sleep(5)


def snapshot():
    with lock:
        reading = dict(state["reading"]) if state["reading"] else None
        status = {k: state[k] for k in ("connected", "device", "error")}
        points = list(history)
    age = None
    if reading:
        age = round(time.monotonic() - reading.pop("_monotonic"), 1)
        reading["age_seconds"] = age
    fresh = status["connected"] and age is not None and age <= stale_after
    return status, reading, points, fresh


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, reading, points, fresh = snapshot()
        path = self.path.split("?")[0].rstrip("/") or "/"
        if path in ("/", "/status"):
            code, body = 200, {**status, "fresh": fresh, "reading": reading}
        elif path == "/health":
            code, body = (200 if fresh else 503), {"ok": fresh, **status}
        elif path == "/temperature":
            if fresh:
                code, body = 200, reading
            else:
                code, body = 503, {"error": status["error"] or "no fresh reading", "last": reading}
        elif path == "/history":
            code, body = 200, points
        else:
            code, body = 404, {"error": "not found"}
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def main():
    global stale_after
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--interval", type=float, default=5, help="seconds between probe reads")
    parser.add_argument("--once", action="store_true", help="print one reading and exit")
    args = parser.parse_args()
    if args.once:
        try:
            print(json.dumps(asyncio.run(read_once())))
        except Exception as exc:
            print(json.dumps({"error": str(exc) or type(exc).__name__}))
            raise SystemExit(1)
        return
    stale_after = max(30.0, args.interval * 3)

    server = ThreadingHTTPServer((args.host, args.port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    log(f"serving on http://{args.host}:{args.port}")
    try:
        asyncio.run(ble_loop(args.interval))
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
