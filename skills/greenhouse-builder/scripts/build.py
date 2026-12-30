#!/usr/bin/env python3
"""Build the greenhouse page from the bundled file, with an optional preset design."""
import argparse, hashlib, json, re, sys
from pathlib import Path

ASSET = Path(__file__).resolve().parent.parent / "assets" / "greenhouse-builder.html"
CLAD = ["ice", "clear", "ll2", "ll3", "twin", "steel", "film"]
STEEL = ("dover-white surfmist classic-cream southerly paperbark evening-haze shale-grey dune bluegum "
         "windspray gully wallaby pale-eucalypt basalt jasper woodland-grey ironstone deep-ocean "
         "cottage-green manor-red monument night-sky").split()
PAINT = ("none white cream light-grey mid-grey charcoal black sage-green dark-green pale-blue navy barn-red "
         "terracotta yellow-ochre dark-brown").split()
ROUND, SQUARE = ["80", "100", "130", "150", "175", "200"], ["s90", "s100", "s115", "s125", "s140", "s150"]
LL2, LL3 = ["clear", "opal", "cream", "bronze", "grey"], ["frost", "platinum", "gunmetal"]
WALLS = ["A", "B", "H", "S"]
BIG = ["90x45", "120x45", "140x45", "190x45", "240x45", "290x45"]
SIZES = {"raf": BIG, "hip": BIG, "ridge": BIG, "beam": BIG, "rb": ["70x35", "90x35", "70x45", "90x45"],
         "wb": ["70x45", "90x45", "120x45", "140x45", "190x45"]}
RANGE = {"L": (2.4, 12), "W": (2, 5.4), "W2": (2, 5.4), "H": (2.1, 3), "TP": (0, 12), "fd": (0.45, 1.5)}
PITCH = {"S": (5, 12), "H": (10, 30), "C": (10, 30)}
ENUM = {"rt": ["S", "H", "C"], "rp": [3, 4, 5.4], "shape": ["R", "A"], "grade": ["10", "12"], "treat": ["3", "4"],
        "pshape": ["R", "S"], "ptreat": ["4", "5"], "roof": CLAD, "wall": CLAD + ["pine"], "wallp": PAINT,
        "roofc": STEEL, "wallc": STEEL, "roofl": LL2, "walll": LL2, "roofh": LL3, "wallh": LL3,
        "R": [0, 1, 2], "T": ["", "t2", "t3", "t5"], "TW": WALLS}
MATERIAL = {"k": CLAD + ["pine"], "c": STEEL, "l": LL2, "h": LL3, "p": PAINT}
BRACE = ["rec", "st8", "st10", "wood", "ply", "eng", "none"]
SITE = {"st": ["ACT", "NSW", "NT", "QLD", "SA", "TAS", "VIC", "WA"], "rg": ["A", "B1", "B2", "C", "D"],
        "tc": ["3", "2.5", "2", "1"], "sh": ["FS", "PS", "NS"], "sl": list("01234"), "hp": list("01234")}
PRICE = {f"p{z}{t}" for z in ROUND + SQUARE for t in ("", "_5")} | set("pine flsh paint pnail conc hinge latch vent rs bs cb tie nail gut fit brk down leaf flush pipe "
            "t2 t3 t5 pad tkfit st8 st10 tens ply eng cap gcn".split()) | set(CLAD)
TIMBER = re.compile(r"t(35|9035|70|90|120|140|190|240|290)(_(123|104|124))?")


def number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate(cfg):
    """Return (errors, design). The page silently ignores bad values, so catch them here."""
    err = []
    if not isinstance(cfg, dict):
        return ["config must be a JSON object"], {}
    err += [f"unknown part '{k}': use design and prices" for k in cfg if k not in ("design", "prices")]
    d, prices = cfg.get("design", {}), cfg.get("prices", {})
    if not isinstance(d, dict) or not isinstance(prices, dict):
        return err + ["design and prices must be objects"], {}
    d = json.loads(json.dumps(d))

    def choice(name, v, allowed):
        if not any(type(v) is type(a) and v == a for a in allowed):
            err.append(f"{name} is {v!r}: use one of {allowed}")

    rt = d.get("rt", "S")
    limits = {**RANGE, "P": PITCH.get(rt if isinstance(rt, str) else "S", (5, 30))}
    for k, v in d.items():
        if k in limits:
            lo, hi = limits[k]
            if not number(v) or not lo <= v <= hi:
                err.append(f"{k} is {v!r}: must be a number from {lo} to {hi}")
        elif k in ENUM:
            choice(k, v, ENUM[k])
        elif k == "sz" and isinstance(v, dict):
            posts = SQUARE if d.get("pshape") == "S" else ROUND
            sizes = {**SIZES, "ps": posts, "pb": posts if posts is SQUARE else ROUND[2:]}
            if ("pb" in v) != ("ps" in v):
                err.append("sz needs both pb and ps, or neither")
            for m, z in v.items():
                choice(f"sz.{m}", z, sizes[m]) if m in sizes else err.append(f"unknown timber member '{m}'")
        elif k == "brace" and isinstance(v, dict):
            for w, t in v.items():
                if w == "R":
                    choice("brace.R", t, ["rec", "st8", "st10", "eng", "none"])
                elif w in WALLS:
                    choice(f"brace.{w}", t, BRACE)
                else:
                    err.append(f"unknown wall '{w}' in brace")
        elif k == "V" and isinstance(v, dict):
            for w, n in v.items():
                choice(f"V.{w}", n, [0, 1, 2, 3, 4]) if w in WALLS else err.append(f"unknown wall '{w}' in V")
        elif k == "doors" and isinstance(v, list):
            if len(v) > 4:
                err.append("at most 4 doors")
            for i, o in enumerate(v, 1):
                if not isinstance(o, dict) or set(o) != {"w", "p"} or o["w"] not in WALLS or not number(o["p"]) or o["p"] < 0:
                    err.append(f"door {i} must be like {{\"w\": \"A\", \"p\": 1.1}}")
        elif k == "wl" and isinstance(v, dict):
            top = d.get("H", 2.4)
            top = round((top if number(top) else 2.4) - 0.3, 2)
            for w, x in v.items():
                if w not in WALLS or not isinstance(x, dict) or set(x) - {"a", "b", "on", "h"}:
                    err.append(f"wl.{w} must be a wall with any of a, b, on and h")
                    continue
                if "on" in x and not isinstance(x["on"], bool):
                    err.append(f"wl.{w}.on must be true or false")
                if "h" in x and (not number(x["h"]) or not 0.3 <= x["h"] <= top):
                    err.append(f"wl.{w}.h is {x['h']!r}: must be a number from 0.3 to {top}")
                for part in ("a", "b"):
                    y = x.get(part, {})
                    if not isinstance(y, dict):
                        err.append(f"wl.{w}.{part} must be a material")
                        continue
                    for f, z in y.items():
                        if f in MATERIAL:
                            choice(f"wl.{w}.{part}.{f}", z, MATERIAL[f])
                        else:
                            err.append(f"unknown key wl.{w}.{part}.{f}")
        elif k == "site" and isinstance(v, dict):
            for f, x in v.items():
                choice(f"site.{f}", x, SITE[f]) if f in SITE else err.append(f"unknown site key '{f}'")
            if set(v) - {"st"}:
                need = ["rg", "tc", "sh", "sl"] + (["hp"] if v.get("sl", "0") != "0" else [])
                missing = [f for f in need if f not in v]
                if missing:
                    err.append(f"site is missing {missing}: ask the person, or give only st")
                v["on"] = True
        else:
            err.append(f"unknown or malformed design key '{k}'")
    if d.get("T") and d.get("R", 2) == 0:
        err.append("a tank needs a gutter: set R to 1 or 2")
    if d.get("shape") == "A" and rt != "S":
        err.append("shape A only works with a skillion roof: use rt S, or shape R")
    if "rp" in d and rt != "C":
        err.append("rp only applies when rt is C")
    if "W2" in d and d.get("shape") != "A":
        err.append("W2 only applies when shape is A")
    for k, v in prices.items():
        if k not in PRICE and not TIMBER.fullmatch(k):
            err.append(f"unknown price '{k}'")
        elif not number(v) or v < 0:
            err.append(f"price {k} must be a number, 0 or more")
    return err, d


def swap(html, old, new, count=1):
    if html.count(old) != count:
        sys.exit(f"ERROR: the bundled page has changed. Expected {count} of: {old[:70]}")
    return html.replace(old, new)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", help="JSON file, see references/config.md")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if Path(a.out).resolve() == ASSET:
        sys.exit("ERROR: choose another output path, so the bundled page is kept")
    html = ASSET.read_text(encoding="utf-8")
    if a.config:
        try:
            cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            sys.exit(f"ERROR: cannot read config: {e}")
        err, design = validate(cfg)
        if err:
            sys.exit("ERROR: page not built\n- " + "\n- ".join(err))
        prices = cfg.get("prices", {})
        js = lambda o: json.dumps(o, sort_keys=True, allow_nan=False)
        if prices:  # Goes into base(), so "Reset prices" returns to these prices.
            old = "const base=()=>Object.fromEntries(Object.entries(PR).map(([k,v])=>[k,v[2]]));"
            html = swap(html, old, old[:-1].replace("=>Object.fromEntries", "=>({...Object.fromEntries", 1) + f",...{js(prices)}}});")
        if design:
            # Sizes the person did not give are picked to pass the checks. Their own sizes are kept.
            given = js(list(design.get("sz", {})))
            html = swap(html, "o?.S?load(o):fit()}catch{S=DEF();fit()}",
                        f"o?.S?load(o):(load({{S:{js(design)}}}),fit(S,Object.keys(SZ).filter(k=>!{given}.includes(k)),false))}}catch{{S=DEF();fit()}}")
        key = "ghb1-" + hashlib.sha256(js([design, prices]).encode()).hexdigest()[:8]
        html = swap(html, "'ghb1'", f"'{key}'", 2)
    Path(a.out).write_text(html, encoding="utf-8")
    print(f"Built {a.out} ({len(html.encode()) // 1024} KB)")


if __name__ == "__main__":
    main()
