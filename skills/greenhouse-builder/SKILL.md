---
name: greenhouse-builder
description: Builds an interactive web page for designing a timber-framed greenhouse in Australia, with a 3D drawing, parts list, cut list, costs, timber strength check, bracing advice, AS 4055 wind class estimate, rainwater tank, photo placement and PDF drawing sheets. Use whenever someone wants to design, plan, size, price or visualise a greenhouse or glasshouse, or asks for a greenhouse configurator, planner, kit designer or cut list, even if they do not ask for a web page.
license: MIT
---

# Greenhouse builder

The finished page is bundled at `assets/greenhouse-builder.html`. It has no dependencies: the PDF writer and font are inside it, and it works offline. Build from that file. Do not rewrite it from memory or from a description: its geometry, wind and timber calculations are linked, and a recreated version can look right while giving wrong timber sizes to someone who then builds from them.

## Steps

1. **Collect what the person has already said.** Size, roof shape, cladding for each wall, posts, footing depth, doors, vents, tank, site and prices are all optional. Do not interview them: every control is on the page. If they gave nothing, build the standard page.
2. **Write a config file** only if they gave details. Read `references/config.md` for the keys. Use only what they told you. Leave out unknown site details, so the page says "not checked" instead of showing a wind class based on a guess. Leave out timber and post sizes unless they asked for a size: the page picks sizes that pass its checks, and resizes them when the design changes.
3. **Build the page:**
   ```bash
   python3 scripts/build.py --out greenhouse-builder.html
   python3 scripts/build.py --config design.json --out greenhouse-builder.html
   ```
   Run it from this skill's folder, or use full paths. It stops with an error if a value is invalid or out of range. Fix the value with the person; do not work around the limit.
4. **Check the page:**
   ```bash
   python3 scripts/check.py greenhouse-builder.html --config design.json
   ```
   Leave out `--config` for the standard page. This opens the page in a headless browser, confirms the settings loaded, exports a test PDF, and prints the size, cost, wind class and warnings. If it reports SKIPPED, Playwright is not installed: say the page was not tested in a browser.
5. **Deliver the file unchanged.** If a tool for publishing web pages or artifacts is available, use it with the built file, and declare the `downloads` capability if the tool supports capabilities ("Save picture" and "Export PDF" use it. In an ordinary browser they download normally). Otherwise give the person the HTML file.
6. **Reply briefly.** Give the size and approximate cost, and repeat every warning that `check.py` printed, and any bracing it lists as left to an engineer. Mention that "Export PDF" on the page makes scale drawing sheets of every side. Say it is a planning estimate, and that an engineer and a building surveyor or certifier need to confirm the design before anyone builds it.

## If they want the page itself changed

Edit the built copy, not the bundled asset. Read `references/code-map.md` first. Run `check.py` again afterwards.

Keep these in every version:
- the MIT licence comment at the top, which the licence requires
- the Outfit font licence comment beside the built-in font
- the trademark notice at the bottom
- no outside scripts, fonts or libraries: `check.py` fails if the page tries to load any
- "What this tool does not prove", the timber and bracing alarms and the "not engineered" text, because people may build from the result

Do not loosen the timber, bracing or wind calculations to clear a warning. The page already goes up in size where a listed size is enough, so change the design instead: MGP12, a smaller span, recommended bracing, or a door or vent moved to free up wall for bracing. If no listed bracing is enough, set that wall to engineered bracing only if the person agrees to get it designed.

## Limits to be honest about

- **Australia only.** Prices, wind regions, standards and approval rules are Australian. For another country, say so before building. The 3D drawing and cut list still help, but the wind class, approvals and prices do not apply.
- **Simplified checks only:** timber sizes, posts under wind load, and bracing. Many round and rough sawn posts are sold ungraded, so say to ask for a structural grade. Post bays are often narrower than the published bracing ratings are written for, so an engineer must confirm the bracing.
- **Not checked:** post grades, weight on posts, footing depth, hip roof ridge boards, ties and hip joints, cathedral ridge beam joints, brace fixings, door frames, tie-downs, other fixings and snow. Cyclonic regions C and D get no timber or bracing check and need an engineered design.
- **Rules go out of date.** The page's standards and approval notes were checked on 29 December 2026. If it is well after that, tell the person to confirm them at ncc.abcb.gov.au and with their council.
- **Shape.** Skillion, hip or cathedral roof on a rectangle, or a skillion roof on a plan with one angled side. The cathedral roof is a gable held up by a ridge beam on posts, so offer it when someone asks for a gable, and mention the posts. It cannot do domes, hoops or gables with ties. Say so instead of forcing a fit.
