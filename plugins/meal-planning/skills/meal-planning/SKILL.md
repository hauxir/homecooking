---
name: meal-planning
description: >
  Turn a meal idea, recipe, or week of dinners into a real Icelandic shopping run
  — price-compare ingredients between Bónus and Krónan, build the Krónan cart,
  and pair a drink from Vínbúðin. Use when the user asks what to cook, wants a
  weekly meal plan, wants a recipe converted into a shopping list or cart, asks
  what a whole meal will cost, or wants a wine/beer pairing.
  Also holds the household's saved recipes (kalkúnaskip with port cream sauce).
  Triggers: "kalkúnaskip", "turkey", "saved recipe", "what should I cook", "meal plan", "matseðill vikunnar", "shopping
  list for this recipe", "what wine goes with".
---

# Meal planning

The umbrella skill: cooking decisions first, then the store CLIs as the
execution layer. Works best with the `kronan`, `bonus`, and `vinbudin` plugins
installed — degrade gracefully and say so if one is missing.

## The flow

1. **Settle the menu.** Ask for the constraints that actually change the plan —
   how many people, how many nights, anything to avoid, and how much effort
   they want on a weeknight. Don't ask more than that.
2. **Write the recipes out first**, with real quantities per ingredient. The
   shopping list is derived from quantities, not from ingredient names — 400 g of
   mince is one package, 1.2 kg is three.
3. **Consolidate across recipes.** Merge duplicate ingredients into one line
   each, and separate the "probably already in the cupboard" staples (salt,
   oil, flour, pasta) into their own section — ask, don't buy blind.
4. **Price it.** `bonus search "<item>" -j` and `kronan search "<item>" --json`
   for anything meaningful; skip the price check on 200 kr staples. Report the
   basket total per store, not just per item.
5. **Build the cart.** Krónan is the only store that can take an order. Show the
   SKU, name, price, and quantity per line, preview with
   `kronan cart update '<patch>' --dry-run --json`, get one explicit
   confirmation, then apply. Never add to a real cart without that step.
6. **Pair the drink** if it fits the meal: `vinbudin search -c red --max-price N
   --sort value`, and check stock at their Vínbúð with `-s <shop>`.

## Judgement

- **Search in Icelandic.** Both grocery CLIs index Icelandic product names —
  `hakk`, `rjómi`, `laukur`, `paprika`, `nautahakk`. Translate the recipe's
  ingredients before searching, not after failing.
- **The cheapest hit is often the wrong one.** Icelandic search results mix pack
  sizes, brands, and prepared versions of the same word. Read the size and name
  before you pick a SKU, and show your choice to the user.
- **Bónus is usually cheaper, Krónan carries more, only Krónan delivers.** A
  useful answer is often "these six are notably cheaper at Bónus if you're going
  anyway; the rest I'd put in the Krónan cart" — not a single winner.
- **Seasonality and substitution.** If an ingredient isn't stocked, propose the
  substitution *and* what it does to the dish, rather than silently swapping.
- **Respect the shape of the week.** A five-night plan where every meal needs
  90 minutes is a plan that gets abandoned on Tuesday. Reuse ingredients across
  nights so nothing is bought for a single tablespoon.

## Saved recipes

Read the file before answering about a dish that's listed here, and record how
it turned out when the user says.

| Recipe | Reference |
|---|---|
| Kalkúnaskip with port cream sauce, plus turkey breast notes | [references/kalkunaskip.md](references/kalkunaskip.md) |

## Adjacent

- `kronan` — cart, lists, Skundalisti notes, order history, purchase stats.
- `bonus` — prices, offers (`bonus offers` is the weekly tilboð list), stores.
- `vinbudin` — wine/beer/spirits, `--sort value`, per-store stock.
- `ninja-slushi` — frozen drinks, if a slushi is part of the menu.
