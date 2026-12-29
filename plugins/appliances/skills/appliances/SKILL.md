---
name: appliances
description: >
  Operate the kitchen kit in this household — the MATMÄSSIG 4-zone induction hob,
  the IKEA EFTERSMAK built-in oven, the Enders eFLOW PRO 2 TURBO electric grill,
  the Wilfa rice cooker, the VARDAGEN carbon steel pan, the iGrill thermometer,
  and the IKEA SKINANDE dishwasher. Use when the user asks how to run a function
  (booster, turbo zone, timer, pause, child lock, duration/end, eco fan), what
  heat setting, oven temperature and shelf, or grill band a dish wants, why a code
  is showing (F, E3, E4, E8, H, L, SAFE, i10, i20, i30), why the oven won't heat, which pan fits
  which zone, how to cook rice or hold it warm, what a Smart LED colour or probe
  alarm means, how to season or rescue the carbon steel pan, which dishwasher
  programme to run, what can go in the dishwasher, why dishes come out wet or
  streaky, or how to clean any of them. Triggers: "helluborð", "hellan", "ofninn", "grillið", "uppþvottavélin", "dishwasher", "induction hob",
  "what heat setting", "what temperature", "error code", "child lock", "booster",
  "season the pan".
---

# Appliances

One reference file per appliance, distilled from its manual. Read the file
before answering — settings, codes, and limits are model-specific and guessing
at them is how people get told to do the wrong thing to a hot appliance.

## The appliances

| Appliance | Reference |
|---|---|
| MATMÄSSIG induction hob, 4 zones (IKEA 300, 59 cm, 7.35 kW) | [references/matmassig-induction-hob.md](references/matmassig-induction-hob.md) |
| IKEA EFTERSMAK built-in electric oven (704.117.29, type UEOB93NH, 72 l, 2490 W) | [references/ikea-eftersmak-oven.md](references/ikea-eftersmak-oven.md) |
| Enders eFLOW PRO 2 TURBO electric grill (art. 97106, 3000 W) | [references/enders-eflow-pro-2-turbo-grill.md](references/enders-eflow-pro-2-turbo-grill.md) |
| Wilfa INARI RC-5S rice cooker | [references/wilfa-inari-rc-5s-rice-cooker.md](references/wilfa-inari-rc-5s-rice-cooker.md) |
| IKEA VARDAGEN carbon steel frying pan (904.380.11, 28.5 cm) | [references/vardagen-carbon-steel-frying-pan.md](references/vardagen-carbon-steel-frying-pan.md) |
| Weber iGrill Mini Bluetooth meat thermometer | [references/weber-igrill-mini-thermometer.md](references/weber-igrill-mini-thermometer.md) |
| IKEA SKINANDE integrated dishwasher (manual AA-1402782-3, 12 place settings) | [references/ikea-skinande-dishwasher.md](references/ikea-skinande-dishwasher.md) |

Cookware gets a reference too when it needs real technique — the carbon steel pan
has to be seasoned and maintained, and it's the cookware the hob's zone rules
apply to.

The Ninja Slushi has its own plugin (`ninja-slushi`) — use that one for frozen
drinks.

## How to answer

- **Diagnose from the display, not from the symptom alone.** Every complaint
  about an induction hob ("it turned itself off", "it beeps", "it won't heat")
  maps to a specific code or function. Ask what the display shows, then look it
  up in the code table.
- **Separate user error from wiring faults.** `F` and `E4` are things the cook
  did (wrong pan, boiled dry). `E3`, `E8`, and constant beeping are the
  electrical connection — those end with an electrician, not a tip.
- **Match zone → pan → setting, in that order.** The zone is chosen by the
  diameter of the pan base, and only then does the heat setting matter. A pan
  too small for its zone doesn't cook slower, it shows `F` and quits.
- **Say which appliance, when there's a choice.** Searing a steak has three
  answers here — the hob's left front on Booster, the oven's Grilling with Fan, or
  the grill's TURBO ZONE — and they differ in preheat time and cleanup, not just
  temperature.
- **Know the power-sharing trap.** Zones are paired by phase and each phase caps
  at 3700 W, so two big pans in the same column steal power from each other and
  the display flickers between two levels. It looks like a fault and isn't.
- **Cooking advice should land on the appliance's own scale.** When a recipe says
  "medium high" or "simmer", translate it to a number from the hob's cooking
  table. When it says "moderate oven", give a temperature, a function, *and* a
  shelf position from the oven's tables — and remember fan runs 20–40 °C below
  conventional, so a recipe temperature means different numbers on the two.
- **"It won't heat" is usually a setting, not a fault.** On the oven, an unset
  clock, the `SAFE` child lock, or a tripped automatic switch-off all present as
  a dead oven. Check those three before anything else.


## Searing — which appliance

The question that comes up most in this kitchen, and the three answers differ in
crust, cleanup and where the smoke goes:

| | Power into the food | Use it when |
|---|---|---|
| **Hob** — left front + Booster, carbon steel pan | **3200 W**, coupled straight into the pan base | You want maximum crust. Nothing here beats it |
| **Grill** — TURBO ZONE, right side | 3000 W, but through air and cast iron, outdoors in the wind | You want the smoke outside, or you're cooking for more than two |
| **Oven** — Grilling with Fan | Radiant, shelf 1–2 | Large joints and bone-in poultry, not steaks |

Reverse sear suits all three: bring the meat to ~50–52 °C with the iGrill probe,
pull the probe (its cable is only rated to 300 °C), then crust it hard and briefly.
Full technique, plus why the grill underperforms and what to do about it, is in
[references/enders-eflow-pro-2-turbo-grill.md](references/enders-eflow-pro-2-turbo-grill.md).

## Adding an appliance

Drop a new file in `references/` named `<brand>-<thing>.md` and add a row to the
table above. Distil the manual, don't paste it — what earns space is: the
physical layout, the control panel, the display/code table, each function with
its exact timings and limits, the consumable rules, cleaning, and the
troubleshooting table. Skip the guarantee text, the recycling notice, and the
installation chapter unless the appliance is portable. Keep the manufacturer's
exact numbers; they are the part that can't be reasoned out later.
