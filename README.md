# Greenhouse builder

An AI agent skill that builds an interactive web page for designing a timber-framed greenhouse in Australia.

You can choose a skillion, hip or open cathedral roof. The page has a 3D drawing, parts list, cut list, cost estimate, timber size check, bracing advice, wind class estimate, rainwater tank options and a tab for placing the design in a photo of your site.

> **Planning estimate only.** This is not an engineered design or a compliance certificate. Timber sizes and bracing get simplified checks. Posts, footings, tie-downs, fixings and snow are not checked. Have an engineer and a building surveyor or certifier confirm any design before you build it.

## Use the page without AI

**[Open the greenhouse builder](https://scottm70.github.io/greenhouse-builder/)** in your browser. Nothing to install.

To keep your own copy, download [`greenhouse-builder.html`](skills/greenhouse-builder/assets/greenhouse-builder.html) and open it in a web browser. Designs are saved in that browser only.

The website is served from `docs/index.html`, a copy of that file. When you change one, update the other.

## Use it as a skill

The skill is in [`skills/greenhouse-builder`](skills/greenhouse-builder). Add that folder to an AI tool that supports `SKILL.md` skills, then ask something like:

> Design me a 6 by 3 metre greenhouse with an opal roof and a 2,000 L tank.

The build script needs Python 3. The optional browser check also needs [Playwright](https://playwright.dev/python/).

## Limits

- Prices, wind regions, standards and approval rules are Australian. Prices are estimates.
- The standards and approval notes were checked on 29 December 2026. Confirm them at [ncc.abcb.gov.au](https://ncc.abcb.gov.au) and with your council.
- It draws skillion, hip and cathedral roofs, not domes or hoops. Hip and cathedral roofs need square corners.

## Licence

[MIT](LICENSE), copyright 2026 Scott Marshall.

COLORBOND and Laserlite are trademarks of their respective owners. This project is not affiliated with or endorsed by them.
