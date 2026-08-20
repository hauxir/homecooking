---
name: bonus
description: >
  Look up prices, products, stores, and current offers at Bónus (Iceland's
  cheapest grocery chain) using the `bonus` CLI. Use when the user asks what
  something costs at Bónus, wants to compare a grocery price against Krónan,
  is looking for this week's tilboð/offers, needs a Bónus store number, or wants
  their loyalty point rate. Read-only — Bónus has no cart or ordering.
  Triggers: "what does X cost at Bónus", "tilboð", "Bónus offers", "hvað kostar".
---

# Bónus

Drive [bonus-cli](https://github.com/hauxir/bonus-cli). Everything here is
read-only: Bónus has no online cart, so this skill answers price and
availability questions — it can never spend money.

## Setup

The CLI is a Python 3.12+ uv project. Either install it (`uv pip install .`, gives
a `bonus` binary) or run it from a checkout with `uv run bonus ...`. Try `bonus`
first and fall back to `uv run bonus` from the repo directory.

Config is a loyalty card ID and a store ID:

```bash
bonus stores                              # find the store number
bonus login BON12444421495010426 07       # card + Grandi
bonus config-show
bonus logout
```

Prices are per store, so the configured store decides the numbers you get. If the
user asks about a different location, run `bonus stores -j` and mention which
store the answer is for rather than silently reconfiguring theirs. The card ID
lives in the Gripið og greitt app and starts with `BON` — it's a loyalty
identifier tied to their purchases; don't paste it into anything but the CLI.

## Commands

```bash
bonus search "pylsur" -j --limit 20    # products with prices
bonus product 25331 -j                 # detail
bonus stores -j                        # every location + store number
bonus offers -j [--card-id ID]         # current offers/deals
bonus points                           # loyalty point rate
bonus profile -j [--card-id ID]        # loyalty profile
bonus ping                             # API health
bonus login <card> <store> | logout | config-show
```

`-j` / `--json-output` on every data command. Use it whenever you're going to do
arithmetic on the result.

Common store numbers: `07` Fiskislóð/Grandi, `17` Kringlan, `05` Kópavogur,
`04` Hafnarfjörður, `02` Faxafen, `09` Grafarvogur. `bonus stores` is
authoritative.

## Notes

- Search is Icelandic-language; try both the Icelandic word and the brand name
  (`pylsur`, `SS pylsur`). Diacritics are usually optional but the Icelandic term
  matters — "hot dogs" finds nothing.
- Prices are ISK, no decimals.
- Bónus is generally the cheapest of the big chains but has a narrower range than
  Krónan, so "not found at Bónus" is a normal answer — check Krónan before
  concluding an item doesn't exist.
- `offers` is the weekly tilboð list; it's the right source for "what's on sale",
  not `search`.
