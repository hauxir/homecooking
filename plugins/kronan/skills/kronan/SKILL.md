---
name: kronan
description: >
  Shop at Krónan (kronan.is), an Icelandic grocery chain, from the terminal using
  the `kronan` CLI. Use when the user wants to search Icelandic groceries or check
  a grocery price, add things to their Krónan cart, build or edit a shopping list
  or Skundalisti note, review past Krónan orders, or look at what they buy most
  often. Triggers: "add X to my cart", "what does mjólk cost at Krónan",
  "order groceries", "hvað kostar", "búðarferð", "shopping list".
---

# Krónan

Drive [kronan-cli](https://github.com/arnif/kronan-cli) — a CLI over Krónan's
official Public API (`https://api.kronan.is/api/v1/`). Krónan is the only one of
the Icelandic store CLIs that can *change* anything: cart, lists, notes, and
orders are the user's real account.

## Setup

Check first: `kronan status`. If the binary is missing:

```bash
gh repo clone arnif/kronan-cli /tmp/kronan-cli && bash /tmp/kronan-cli/install.sh
```

That installs a prebuilt binary to `~/.local/bin/kronan` (override with
`INSTALL_DIR`). Requires the GitHub CLI. Building from source needs Bun instead.

Auth is an access token the user creates at
<https://kronan.is/adgangur/adgangslyklar> (needs a Krónan account with Auðkenni
e-ID login). They save it themselves — never ask them to paste a token into the
chat:

```bash
kronan token <token>              # stored at ~/.kronan/token
kronan token <token> --name family   # named profile
kronan profiles / kronan profile <name>   # list / switch
kronan logout
```

If several profiles exist, confirm which one is active with `kronan profile`
before touching a cart — putting the family shop on the personal account is a
real mistake.

## Rules

**Always pass `--json`** when you need to read a value out of the output; the
table format is for humans.

**Never run a state-changing command without explicit confirmation** naming the
product and quantity. State-changing: `cart add|set|update|remove|clear`,
`order delete-lines|lower-quantity|toggle-substitution`, `lists create|delete|add|remove|clear`,
`notes add|update|remove|toggle|clear`, `stats ignore|unignore`. Everything else
(`search`, `product`, `categories`, `category`, `cart`, `orders`, `order`,
`lists`, `notes`, `stats`, `me`, `status`) is read-only and safe.

`--dry-run` works on `cart set|update|remove|clear` — use it to show the user the
resulting cart *before* asking for confirmation. This is the preferred flow for
anything touching more than one line.

`kronan me` prints identity data. Don't echo it unprompted.

## Commands

```bash
kronan search "mjolk" --limit 5 --json     # search (ASCII query works)
kronan product <sku> --json                # product detail
kronan categories                          # category tree
kronan category 01-01-02-epli              # products in a category

kronan cart                                # view
kronan cart add <sku> [qty]
kronan cart update <sku|lineId> --quantity N     # 0 removes
kronan cart update '{"02500188":3,"100151784":0}' --dry-run --json   # bulk patch
kronan cart set '[{"sku":"02500188","quantity":3}]'                  # replace all
kronan cart remove <sku|lineId>
kronan cart clear

kronan orders --json                       # history
kronan order <token>                       # detail — token (UUID), not a number
kronan order delete-lines <token> <lineId...>
kronan order lower-quantity <token> <lineId...> --quantity N
kronan order toggle-substitution <token> <lineId...>

kronan lists                               # product lists
kronan lists create <name> [--description "..."]
kronan lists view|delete <token>
kronan lists add <list-token> <sku> [qty] / lists remove <list-token> <sku>

kronan notes                               # Skundalisti shopping note
kronan notes add [--text "..."] [--sku SKU] [--quantity N]
kronan notes update|remove|toggle <line-token>
kronan notes archived                      # completed items

kronan stats --limit 50 --json             # purchase frequency
kronan stats ignore|unignore <id>
kronan me
```

Pagination: `--page`, `--limit`, `--offset`. Destructive list/note commands take
`--force` to skip their own prompt — only use it after the user has confirmed.

## Workflows

**Add a recipe's ingredients.** Search each ingredient with `--json`, show the
user the SKU, name, and price you picked for each line (Icelandic groceries have
many near-identical SKUs — the cheapest hit is not always the right one), get one
confirmation for the whole list, then apply it as a single
`kronan cart update '<patch>'` rather than N separate `cart add` calls.

**Restock the usual.** `kronan stats --limit 50 --json` gives purchase frequency;
propose a cart from it, preview with `--dry-run`, then apply.

**Price-check before buying.** If the `bonus` skill is installed, compare the
same item at Bónus before adding it — see the `meal-planning` skill for the
combined flow.
