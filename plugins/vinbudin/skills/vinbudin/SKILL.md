---
name: vinbudin
description: >
  Search Vínbúðin (ÁTVR), Iceland's state alcohol monopoly, using the `vinbudin`
  CLI — prices, ABV, bottle sizes, per-store stock, country, and value ranking by
  ISK per cl of pure alcohol. Use when the user asks what a wine, beer, or spirit
  costs in Iceland, which Vínbúð has it in stock, what to pair with a meal, or
  what the best value is in a category. Read-only, no login.
  Triggers: "what wine", "ríkið", "Vínbúðin", "is X in stock", "cheapest beer".
---

# Vínbúðin

Drive [vinbudin-cli](https://github.com/hauxir/vinbudin-cli), which reads
Vínbúðin's public print-view search — no login, no cart, no ordering, and no way
to spend money. Alcohol in Iceland is sold only through ÁTVR, so this is the
single authoritative source for price and stock.

## Setup

Python 3.12+. Either `uv pip install .` for a `vinbudin` binary, or `uv run
vinbudin ...` from a checkout. Try the bare command first.

## Commands

```bash
vinbudin search "tia maria"                          # free text
vinbudin search -c beer -t 61IP --sort price         # IPAs, cheapest first
vinbudin search -c red --country italia --max-price 3000
vinbudin search -c strong -s 103                     # only what Kringlan stocks
vinbudin search -c white --vegan --sort abv

vinbudin show 17933          # detail + tasting note + per-store stock
vinbudin show 17933 -s 103   # just one store's stock line
vinbudin stock 17933         # alias of show

vinbudin stores              # every Vínbúð with its shop number
vinbudin categories          # slugs for -c
vinbudin tastes -c beer      # style codes for -t
vinbudin countries -c beer   # countries present, with counts
vinbudin clear-cache
```

Filters: `-c/--category`, `-t/--taste`, `--taste2`, `--country`, `--district`,
`-s/--shop`, `--min-price`, `--max-price`, `--min-size`, `--max-size`,
`--sweetness`, `--unit`, `--season`, `--special-order`, and certification flags
`--vegan --lif --glut --fair --natur --biodyn --sustain`.

Sorting: `--sort relevance|name|price|abv|size|ppl|value`, `-r` to reverse,
`-n N` to cap. Output: `-j/--json-output` (richer than the table —
`alcohol_ml`, `price_per_litre`, `isk_per_cl_alcohol`, full `info` and `stock`)
or `--csv`.

## How to answer well

- **"Best value" means `--sort value`** — ISK per centilitre of pure alcohol, the
  only honest comparison across bottle sizes and strengths. `-V` shows that
  column under any sort. Say which sense of "value" you used.
- **Stock is per store.** Always resolve the user's Vínbúð with `vinbudin stores`
  and pass `-s`, or report the store each stock number belongs to. `show` prints
  ÁTVR's own last-updated timestamp — quote it, the figures lag reality.
- **`※ sérpöntun` means special order**: not on a shelf, ordered in, and
  non-returnable. Flag it; it is not a normal purchase.
- **Free-text search is fuzzy** (`halva` matches *Salvaterra*). Narrow with `-c`
  when a search goes wide.
- **`--country` takes the Icelandic name** but the CLI filters locally, so
  `italia` and `ítalía` both work. A miss lists the countries that *are* in the
  result set; `vinbudin countries -c beer` shows them up front.
- **`--taste2` needs `--taste`** — the CLI refuses the combination otherwise.
- **Icelandic bottlings differ.** Kahlúa here is 16% ABV, not 20%. Trust the ABV
  column over what you know about the brand elsewhere.
- **`--min-price`/`--max-price` mean what they say**, even though the underlying
  site's parameters read backwards.

## Etiquette

Responses are cached in `~/.cache/vinbudin-cli` (an hour; 15 min for product
pages) and requests are serialised with a 300 ms gap. This is a small public
service — don't loop hundreds of queries, and don't reach for `--no-cache`
without a reason.
