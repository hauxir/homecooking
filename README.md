# cooking

A [Claude Code plugin marketplace](https://docs.claude.com/en/docs/claude-code/plugins)
for cooking and groceries in Iceland. Each plugin wraps a CLI that already exists;
the skills teach Claude when to reach for it and how not to misuse it.

## Install

```bash
/plugin marketplace add hauxir/cooking
/plugin install meal-planning@cooking
```

Or from the shell:

```bash
claude plugin marketplace add hauxir/cooking
claude plugin install kronan@cooking
claude plugin list
claude plugin update kronan
```

## Plugins

| Plugin | What it does | Backing CLI |
|---|---|---|
| `meal-planning` | Menu → shopping list → cart → drink pairing | (orchestrates the others) |
| `kronan` | Search, cart, lists, Skundalisti notes, orders, purchase stats | [arnif/kronan-cli](https://github.com/arnif/kronan-cli) |
| `bonus` | Prices, products, stores, weekly offers | [hauxir/bonus-cli](https://github.com/hauxir/bonus-cli) |
| `vinbudin` | Wine/beer/spirits: price, ABV, per-store stock, value ranking | [hauxir/vinbudin-cli](https://github.com/hauxir/vinbudin-cli) |
| `appliances` | MATMÄSSIG hob, EFTERSMAK oven, Enders grill, Wilfa rice cooker, iGrill thermometer, VARDAGEN pan, SKINANDE dishwasher | (no CLI — distilled manuals) |
| `ninja-slushi` | Ninja Slushi presets, texture, sugar/alcohol limits, recipes | [hauxir/ninja-slushi-skill](https://github.com/hauxir/ninja-slushi-skill) (referenced, not vendored) |

`ninja-slushi` lives in its own repo and is pulled in by reference — the
marketplace entry points at that repo's `.claude` subdirectory, so it stays a
standalone skill there and updates independently of this one.

Only `kronan` can change anything (it holds a real cart and real orders); its
skill requires explicit confirmation before every state-changing command. `bonus`
and `vinbudin` are read-only.

## The CLIs

The plugins do not bundle the CLIs. Install them separately:

```bash
# Krónan — prebuilt binary to ~/.local/bin/kronan (needs gh)
gh repo clone arnif/kronan-cli /tmp/kronan-cli && bash /tmp/kronan-cli/install.sh
kronan token <token>          # from https://kronan.is/adgangur/adgangslyklar

# Bónus — Python 3.12+
git clone https://github.com/hauxir/bonus-cli && cd bonus-cli && uv pip install .
bonus login <CARD_ID> <STORE_ID>

# Vínbúðin — Python 3.12+, no login
git clone https://github.com/hauxir/vinbudin-cli && cd vinbudin-cli && uv pip install .
```

## Layout

```
.claude-plugin/marketplace.json     the marketplace index
plugins/<name>/
  .claude-plugin/plugin.json        plugin manifest
  skills/<name>/SKILL.md            the skill itself
```

## Developing

```bash
claude plugin validate .                    # check every manifest
claude plugin marketplace add ./            # add this checkout as a local marketplace
claude plugin tag plugins/kronan            # cut a kronan--v0.1.0 release tag
```

Bump the `version` in `plugins/<name>/.claude-plugin/plugin.json` when a plugin
changes; `claude plugin update` follows the default branch.

## License

MIT
