# Glen Medical Associates website — guide for AI assistants

The owners of this site are not developers. They describe changes in plain language; you make the change, check it, and publish it.

## How the site is built

- `src/*.html` holds the body of each page (Home `index.html`, `providers.html`, `concierge.html`, `insurance.html`, `contact.html`). Edit page content here.
- `build.py` adds the shared header, menu, phone numbers and footer, and writes the finished pages to `site/`. Change shared parts (menu, footer, page titles, phone numbers in the header) in `build.py`.
- `site/assets/styles.css` controls the look (colors are the variables at the top). `site/assets/main.js` runs the menu, tabs and insurance search. `site/assets/images/` holds the photos.
- Never edit `site/*.html` directly; it is overwritten. After any change to `src/` or `build.py`, run `python3 build.py`.

## Publishing

Every push to `main` publishes the site automatically through GitHub Pages (`.github/workflows/pages.yml`), usually within a minute. Commit with a short plain-English message describing the change.

## Rules

- Medical and insurance facts (bios, credentials, insurance plans, fees, hours, phone numbers) must come from the practice. Never invent or guess them; ask.
- Keep the existing look: brand blue `#0596c2`, Fraunces headings, Inter body text, rounded shapes. Reuse existing sections and classes rather than adding new styles.
- Check every page still works on a phone-width screen.
- `research/` holds the audit of the old site; it is reference only.
- The site currently tells search engines not to index it (`robots` meta in `build.py` and `site/robots.txt`). Remove both when it goes live on glenmed.com, and add a `site/CNAME` file containing the domain.
