# Weber iGrill Mini — Bluetooth meat thermometer

Single-probe Bluetooth thermometer with a colour "Smart LED" ring, a magnetic
base and a phone app. It has **no screen** — the LED gives you a coarse read and
the Weber iGrill app gives you the number, the graph and the alarms.

| | |
|---|---|
| Battery | **CR2032** coin cell |
| Probes | 1 (meat probe included; Pro and Pro Ambient probes sold separately) |
| App | Weber iGrill, iOS 7.0+ / Android 4.3+ with Bluetooth 4.0 |
| Support | support.weber.com · support@weberstephen.com |

**In the box:** iGrill Mini, CR2032 (fitted, with a pull-tab), one meat probe, one
red probe colour indicator, one probe holster, one adhesive magnetic disc, quick
guide.

The supplied manual for this unit is the **Danish** edition; the terminology
below is translated, but the app's own labels are in English as quoted.

## First run

1. Install the Weber iGrill app and turn Bluetooth on.
2. Pull the top off the base — hold the base in one hand and lift the top with the
   other.
3. Underneath, twist the battery cover **anticlockwise** and **remove the plastic
   tab** so the cell contacts the terminals. Refit the cover, put the top back on.
4. Plug the probe into the socket on the unit.
5. **Pair from inside the app**, not from the phone's Bluetooth settings: switch
   the unit on next to the phone, open the app, and pick it from "Available
   Products". Accept the pairing request.

Pairing through the app is the part people get wrong — the phone's Bluetooth
menu alone will not connect it.

## On, off and auto-off

- **On:** short press of the button in the middle of the front plate. The LED
  flashes blue while it waits to pair.
- **Off:** hold the same button several seconds — the LED goes solid white, then
  out.

Auto-off depends on what it's doing, and one of the three cases is a battery
killer:

| Situation | Behaviour |
|---|---|
| No probe, not paired | Switches off after **5 minutes** |
| Probe connected, not paired | Switches off after **8 hours** |
| **Paired, no probe connected** | **Stays on until the battery is flat** |

## Mounting

The base is magnetic — stick it to a **cool** part of the grill or smoker. The top
lifts off, rotates 180° and goes back on, so you get two viewing angles.

For non-magnetic surfaces there's an adhesive magnetic disc: clean the surface
thoroughly, peel the film, stick it down, and **let it bond for 6–12 hours**
before hanging the thermometer on it.

> **The magnetic base is not heat resistant.** The manual's rule of thumb: if the
> surface is too hot to touch, it's too hot for the base. On the Enders grill that
> means the trolley side or shelf, not the hood.

## Probes

- Push the probe into the **thickest, central part** of the meat — that's what
  makes the reading mean anything.
- **Route the cable away from flame and hot metal.** Limits: the standard meat
  probe up to **300 °C**, the Pro probes up to **326 °C**, and **neither below
  −30 °C**.
- Anything **below −30 °C or above 300 °C won't display in the app and will make
  the probe drop its connection** — a "dead probe" mid-cook is often just a cable
  lying somewhere too hot.
- The **Pro Ambient probe** (separate purchase) measures air temperature: clip it
  **between two grates** inside the grill, smoker or oven, with the tip not
  touching the metal. That's the honest way to check what the Enders hood
  thermometer or the EFTERSMAK's dial is actually doing.
- The coloured probe indicator is **only for identifying probes in the app** — it
  is not heat protection.

**Cleaning:** wipe with a damp cloth or kitchen paper after use. **Not dishwasher
safe, not waterproof, never immerse.** Keep water away from the cable and from the
junction where the cable and heat-shrink meet the probe — that joint is where
water kills probes.

**Holster:** magnetic, stores under the unit. Clip segment bottom-left and logo
centred, feed the probe in with the **tip pointing down** and about **1.3 cm**
between probe and cable channel, then wind the cable **clockwise** around the
holster and tuck the adapter end into the channel.

## Smart LED

**Connection**

| LED | Means |
|---|---|
| Solid white | Powering off, or reset complete |
| Solid blue | New device paired |
| Flashing blue | Waiting to pair, or no alarm set |

**Max-temperature alarm**

| LED | Means |
|---|---|
| Solid green | At starting temperature |
| Solid yellow | **15° from target** |
| Solid orange | **5° from target** |
| Flashing red | Target reached |
| Solid red | Target reached and alarm acknowledged |

**Range alarm** — solid green in range, flashing red out of range.

Acknowledge an alarm in the app, or by pressing **<** or **>** on the unit.

## Alarms

Two kinds:

- **Max** — sounds when the probe hits the set temperature.
- **Range** — sounds when the probe goes above the high or below the low limit.

The app carries **presets by meat and doneness**; tap one to arm it, or set any
custom temperature. To start: tap **"Set up Cook"** next to the probe's
temperature, choose the meat, choose the doneness, optionally rename the probe or
set its colour, then **"Start Cooking"**.

**Pre-alarm** warns you as you approach the target. Default **10° below** target,
settable to **5°, 10°, 15° or 20°**, under the menu → *Product Settings* →
*Pre-Alarm*, then Save.

**If you can't hear alarms**, the fault is nearly always the phone: enable
Notifications and Sounds for the Weber iGrill app (iOS: Settings → Notifications
→ Weber iGrill; Android: Settings → Apps → Weber iGrill), turn the volume up and
turn vibrate-only off.

## Other app functions

- **Timers** — iGrill logo → *Timers* → *Create New*, title it, set the length on
  the scroll wheels, Save, then enable it with the slider.
- **Graph** — temperature over time; tap it, then *More*, to export as **CSV** or
  clear the history. **Clearing wipes all data for that cook.**
- **Globe** — other people's posts around the world; you only appear on it if you
  share via Facebook.
- **Proximity sensor** — to save power it deactivates at roughly **10 m** away and
  wakes at roughly **1.5 m**, based on Bluetooth signal strength, so walls and
  floors change the real distances.

## Reading it without the app

[`scripts/igrill_server.py`](../scripts/igrill_server.py) connects to the
thermometer over Bluetooth from the Mac and serves the probe as JSON, so a cook
can be followed from here instead of from the phone.

Check whether it is already running before starting it:

```sh
curl -s localhost:8765/status          # always 200 if the bridge is up
scripts/igrill_server.py               # start it (leave it running in the background)
```

| Endpoint | Returns |
|---|---|
| `GET /temperature` | Latest reading: `celsius`, `fahrenheit`, `probe_connected`, `battery_percent`, `age_seconds`. 503 if there is no fresh reading |
| `GET /history` | Every reading since the bridge started (time and °C, one every 5 s, last 2000) — use it for rate of climb and time-to-target |
| `GET /health` | 200 while a fresh reading exists, else 503 |
| `GET /status` | Connection state and the last error |

`scripts/igrill_server.py --once` prints a single reading and exits, for a spot
check when the bridge isn't running.

**The iGrill accepts one Bluetooth connection at a time.** A phone that has been
paired through the Weber app grabs it back on its own, even with the app closed,
and then the bridge reports "no iGrill found". Turn Bluetooth off on the phone in
Settings; the LED goes from solid to flashing blue and the bridge connects within
a few seconds. The reverse also holds: the Weber app can't see the thermometer
while the bridge has it.

Readings are whole degrees. The history lives in memory and is lost when the
bridge stops.

## Troubleshooting

**It won't turn on.** New unit: the plastic tab is still in the battery
compartment — remove it. Otherwise fit a fresh **CR2032**.

**It won't pair.**

- *iPhone/iPad/iPod Touch:* in Bluetooth settings tap the blue (i) next to it and
  **Forget This Device**; turn Bluetooth off; shut the phone down fully; pull the
  top off the base; **with the unit still on**, take off the battery cover and
  hold the reset button with a pin or probe tip **until the ring lights white**;
  refit cover and top; restart the phone, Bluetooth on, and pair from the app's
  device list.
- *Android:* same sequence, but **unpair** in Bluetooth settings and hold the
  reset button for **5 seconds**. The app also has *More → Support → Restart
  Android Bluetooth* if Bluetooth itself is misbehaving.
- If it doesn't appear in Bluetooth settings at all, remember that pairing and
  connection happen **through the app**.

**App misbehaving on iOS** — it needs iOS 7.0 or later; force-close it from the
app switcher with the unit paired and a probe attached, then reopen.
