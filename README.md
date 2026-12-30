# Greenhouse builder

An AI agent skill that builds an interactive web page for designing a timber-framed greenhouse in Australia. The page is one HTML file with **no dependencies**: no libraries, no outside fonts or scripts, no server and no account. It works offline.

You can choose a skillion, hip or open cathedral roof. Each wall can have its own cladding, with a different material at the bottom, including painted treated pine palings. Posts can be round or square, treated to H4 or H5, with a footing depth you choose. The page has a 3D drawing, parts list, cut list, cost estimate, timber and post size check, bracing advice, wind class estimate and rainwater tank options. Timber sizes and bracing adjust when the design changes. It can place the design in a photo of your site, and export a PDF with scale drawing sheets of every side.

> **Planning estimate only.** This is not an engineered design or a compliance certificate. Timber sizes, wall posts and bracing get simplified checks. Footing depth, tie-downs, fixings and snow are not checked. Have an engineer and a building surveyor or certifier confirm any design before you build it.

## Use the page without AI

**[Open the greenhouse builder](https://scottm70.github.io/greenhouse-builder/)** in your browser. Nothing to install, and nothing loads from other sites.

To keep your own copy, download [`greenhouse-builder.html`](skills/greenhouse-builder/assets/greenhouse-builder.html) and open it in a web browser. It works without an internet connection, apart from the links to government rules. Designs are saved in that browser only.

The website is served from `docs/index.html`, a copy of that file. When you change one, update the other.

## Use it as a skill

The skill is in [`skills/greenhouse-builder`](skills/greenhouse-builder). Add that folder to an AI tool that supports `SKILL.md` skills, then ask something like:

> Design me a 6 by 3 metre greenhouse with an opal roof and a 2,000 L tank.

The page needs nothing but a browser. To build a page with a preset design, the skill's script uses Python 3 with no added packages. An optional test script uses [Playwright](https://playwright.dev/python/).

## Limits

- Prices, wind regions, standards and approval rules are Australian. Prices are estimates.
- The standards and approval notes were checked on 29 December 2026. Confirm them at [ncc.abcb.gov.au](https://ncc.abcb.gov.au) and with your council.
- It draws skillion, hip and cathedral roofs, not domes or hoops. Hip and cathedral roofs need square corners.

## Licence

[MIT](LICENSE), copyright 2026 Scott Marshall.

The page includes the Outfit font, copyright 2021 The Outfit Project Authors, under the [SIL Open Font License 1.1](skills/greenhouse-builder/assets/Outfit-OFL.txt).

COLORBOND and Laserlite are trademarks of their respective owners. This project is not affiliated with or endorsed by them.
