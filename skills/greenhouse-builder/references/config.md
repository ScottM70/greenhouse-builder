# Config keys

A JSON object with two optional parts, `design` and `prices`. Every key is optional; anything left out uses the page's default. Lengths are in metres.

```json
{
  "design": {
    "L": 6, "W": 3, "H": 2.4, "P": 5,
    "roof": "ll2", "roofl": "opal", "wall": "clear",
    "doors": [{"w": "A", "p": 1.1}],
    "V": {"H": 2, "S": 1, "A": 0, "B": 0},
    "R": 2, "T": "t2", "TW": "S",
    "site": {"st": "TAS", "rg": "A", "tc": "2.5", "sh": "PS", "sl": "0"}
  },
  "prices": {"ice": 16.2, "conc": 8.5}
}
```

## design

| Key | Meaning | Allowed | Default |
|---|---|---|---|
| `rt` | Roof shape | `S` skillion, `H` hip, `C` cathedral (two slopes, open to the ridge) | `S` |
| `rp` | Most distance between ridge posts, only with `rt` `C` | 3, 4 or 5.4 | 3 |
| `shape` | Corners | `R` all square, `A` one angled side (skillion only) | `R` |
| `L` | Length | 2.4 to 12 | 6 |
| `W` | Width (at end A if angled) | 2 to 5.4 | 3 |
| `W2` | Width at end B, only with `shape` `A` | 2 to 5.4 | 2 |
| `H` | Wall height (lowest wall on a skillion) | 2.1 to 3 | 2.4 |
| `P` | Roof slope, degrees | skillion 5 to 12, others 10 to 30 | skillion 5, hip 20, cathedral 15 |
| `grade` | Timber strength | `10` MGP10, `12` MGP12 | `10` |
| `treat` | Treatment | `3` H3, `4` H4 | `3` |
| `sz` | Timber sizes | see below | |
| `brace` | Bracing for each wall and the roof | see below | all `rec` |
| `roof`, `wall` | Cladding | see below | `ice` |
| `doors` | Up to 4 of `{"w": wall, "p": metres along it}` | walls below | one at each end |
| `V` | Vents on each wall | 0 to 4 each | `H` 2, others 0 |
| `R` | Rainwater | 0 none, 1 gutter, 2 gutter and diverter | 2 |
| `T` | Tank | empty, `t2` 2,000 L, `t3` 3,000 L, `t5` 5,000 L | empty |
| `TW`, `TP` | Tank wall, and metres along it | | `S`, 1.5 |
| `site` | Wind site details | see below | not checked |

`grade`, `treat` and all `site` values are strings. A tank needs `R` of 1 or 2.

**Walls:** `H` high side and `S` low side on a skillion, or back side and front side on the other roofs, `A` end A, `B` end B. Positions run from end A on the long sides, and from the high or back side on the ends. A cathedral roof has a post in the middle of each end wall, so a door cannot go there.

**Timber sizes (`sz`):**
- `raf` rafters, `beam` beams, `hip` hip rafters and `ridge` cathedral ridge beam: `90x45`, `120x45`, `140x45`, `190x45`, `240x45`, `290x45` (default `140x45`, or `190x45` for `hip` and `ridge`)
- `rb` roof battens: `70x35`, `90x35`, `70x45`, `90x45` (default `70x45`)
- `wb` wall battens: `70x45`, `90x45`, `120x45`, `140x45`, `190x45` (default `90x45`)

**Bracing (`brace`):** an object with any of `H`, `S`, `A`, `B` and `R` for the roof, for example `{"A": "ply", "R": "st10"}`.
- `rec` recommended strap, which picks the size and number of bays for the wind class. Leave a wall out to get this.
- A hip roof needs no `R` value: its hip rafters brace it
- `st8` strap 30x0.8, `st10` strap 30x1.0, `none` no bracing
- `eng` engineered bracing designed by others. The page does not check it, and leaves it out of the cost unless the `eng` price is set
- `wood` crossed timber braces and `ply` plywood panels, for walls only

Use anything but `rec` only when the person asked for it. Never choose `eng` just to clear a warning: it means an engineer is designing that bracing. The page warns if their choice is too light.

**Cladding:** `ice` diffused polycarbonate, `clear` clear polycarbonate, `ll2` Laserlite 2000, `ll3` Laserlite 3000, `twin` twin-wall polycarbonate, `steel` COLORBOND corrugated, `film` greenhouse film.

**Cladding colours:** use the key for the chosen cladding.
- `ll2`: `roofl`, `walll`: `clear`, `opal`, `cream`, `bronze`, `grey`
- `ll3`: `roofh`, `wallh`: `frost`, `platinum`, `gunmetal`
- `steel`: `roofc`, `wallc`: `dover-white`, `surfmist`, `classic-cream`, `southerly`, `paperbark`, `evening-haze`, `shale-grey`, `dune`, `bluegum`, `windspray`, `gully`, `wallaby`, `pale-eucalypt`, `basalt`, `jasper`, `woodland-grey`, `ironstone`, `deep-ocean`, `cottage-green`, `manor-red`, `monument`, `night-sky`

**Site:** give `rg`, `tc`, `sh` and `sl` together, or give only `st`. The build stops if some are missing, because the page would fill the gap with a guess.
- `st` state: `ACT`, `NSW`, `NT`, `QLD`, `SA`, `TAS`, `VIC`, `WA`
- `rg` wind region: `A` most of southern Australia, `B1` Brisbane and Gold Coast, `B2` Geraldton, `C` and `D` cyclonic north
- `tc` openest ground within 500 m: `3` suburb, `2.5` acreage or outer suburb, `2` open farmland, `1` open water or treeless plain
- `sh` shelter: `FS` two rows of houses all round, `PS` some houses or sheds, `NS` little or none
- `sl` steepest slope nearby: `0` under 1 in 20, `1` to 1 in 10, `2` to 1 in 5, `3` to 1 in 3, `4` steeper
- `hp` place on the hill, required unless `sl` is `0`: `0` lower third, `1` middle, `2` top of a hill up to 10 m, `3` 10 to 30 m, `4` over 30 m

## prices

Australian dollars, replacing the default for that item. Per metre: `p130` and `p80` posts, `ice`, `clear`, `ll2`, `ll3`, `twin`, `steel`, `film`, `gut` gutter, `pipe` diverter pipe. Each: `conc` concrete bag, `hinge`, `latch`, `vent` opener set, `rs` roofing screw, `bs` batten screw, `cb` coach bolt, `tie` rafter tie-down, `nail` fixings box, `fit` gutter fittings, `brk` gutter bracket, `down` downpipe, `leaf` leaf screen, `flush` first flush kit, `t2`, `t3`, `t5` tanks, `pad` tank base, `tkfit` tank connection, `st8` and `st10` 30 m strap rolls, `tens` strap tensioner, `ply` plywood sheet, `eng` engineered bracing for one wall or the roof (default 0), `cap` 3 m length of roof capping, `gcn` gutter corner.

Framing timber is per metre: `t70`, `t90`, `t120`, `t140`, `t190`, `t240`, `t290` (all x45), `t35` (70x35) and `t9035` (90x35). These are MGP10 H3. Add `_123` for MGP12 H3, `_104` for MGP10 H4 or `_124` for MGP12 H4, for example `t140_123`.
