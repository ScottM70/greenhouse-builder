# Code map

One HTML file, no build step or libraries. It loads the Outfit font from Google Fonts and falls back to the system font. Search for these names:

| To change | Look for |
|---|---|
| Colours and type | `:root{` at the top. Pairs are light and dark mode |
| Cladding types and colours | `CL`, `CB`, `LL2`, `LL3` |
| Tanks | `TANK` |
| Prices and item names | `PR`, and `TP` for timber |
| Default design | `DEF` |
| Roof shapes | `rt` in `calc` and `scene`: `hip`/`hp` for hip, `cat`/`cg` for cathedral. Slope limits are in `PITCH` |
| Slider limits | `<input type="range"` for `L`, `W`, `W2`, `H`, `P` |
| Wind class | `wind(o)` |
| Timber check | `timber(s,wd,g)` |
| Bracing check and ratings | `brace(s,wd,g)`, `BR`, and `BT` for names |
| Quantities, layout and cut list | `calc(s,pr)` |
| 3D drawing | `scene(c,o)` |
| Standards and approval text | `rules()` |
| Screen updates | `show()` |
| Checking saved or preset data | `okS(o)`, `load(o)` |
| Photo tab | `photoG()`, `drawPhoto()` |

- `calc` feeds the drawing, parts, cut list and cost. Change a dimension there, not in the drawing alone, or they will disagree.
- A new cladding needs an entry in both `CL` and `PR`.
- `okS` drops values it does not recognise. New design settings must be added to both `DEF` and `okS`, or they will not save.
- Designs are saved in the browser under one storage key. `build.py` gives each preset page its own key, so an older saved design does not replace the preset.
