"""Assemble the static site: shared header/footer + each page body in src/ -> site/*.html.

Run: python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "site"

PAGES = {
    # file: (title, description, nav key)
    "index.html": ("Glen Medical Associates | Internal Medicine in Glenview, IL",
                   "Glen Medical Associates is an internal medicine practice on the Glen in Glenview, Illinois, focused on prevention, with concierge and traditional care.", "home"),
    "providers.html": ("Our Providers | Glen Medical Associates",
                       "Meet Thomas Ficho, M.D., Ph.D., Videsha Kulkarni, M.D., and Rebecca Romano, A.P.N., C.N.P., at Glen Medical Associates in Glenview, IL.", "providers"),
    "concierge.html": ("Concierge Medicine with Dr. Thomas Ficho | Glen Medical Associates",
                       "Direct access, longer visits and a strong focus on prevention: the concierge internal medicine practice of Dr. Thomas Ficho in Glenview, IL.", "concierge"),
    "insurance.html": ("Insurance | Glen Medical Associates",
                       "See the insurance plans accepted at Glen Medical Associates and how insurance works with concierge care.", "insurance"),
    "contact.html": ("Contact | Glen Medical Associates",
                     "Glen Medical Associates, 2550 Compass Road, Suite C-D, Glenview, IL 60026. Office 847-998-0010.", "contact"),
}

NAV = [("home", "index.html", "Home"), ("providers", "providers.html", "Providers"),
       ("concierge", "concierge.html", "Concierge Care"), ("insurance", "insurance.html", "Insurance"),
       ("contact", "contact.html", "Contact")]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="assets/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
<div class="topbar">
  <div class="wrap">
    <div><span class="hide-sm">2550 Compass Road, Suite C-D, Glenview, IL</span></div>
    <div><span>Office <a href="tel:8479980010">847-998-0010</a></span><span>Concierge <a href="tel:8478615566">847-861-5566</a></span></div>
  </div>
</div>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Glen Medical Associates home"><img src="assets/images/logo.png" alt="Glen Medical Associates"></a>
    <button class="menu-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="nav" aria-label="Main">
{nav}
      <a class="btn btn-primary" href="https://drthomasficho.hint.com/login/request" target="_blank" rel="noopener">Concierge Portal</a>
    </nav>
  </div>
</header>
<main>
"""

FOOT = """</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="footer-logo"><img src="assets/images/logo.png" alt="Glen Medical Associates"></div>
        <p>Internal medicine with a focus on prevention, on the Glen in Glenview, Illinois. In private practice since 1985.</p>
      </div>
      <div>
        <h4>Visit</h4>
        <p>2550 Compass Road<br>Suite C-D<br>Glenview, IL 60026</p>
        <a href="https://maps.app.goo.gl/cAQ7AvKThAqeJ33d7" target="_blank" rel="noopener">Get directions &rarr;</a>
      </div>
      <div>
        <h4>Providers</h4>
        <ul>
          <li><a href="providers.html#ficho">Thomas Ficho, M.D., Ph.D.</a></li>
          <li><a href="providers.html#kulkarni">Videsha Kulkarni, M.D.</a></li>
          <li><a href="providers.html#romano">Rebecca Romano, A.P.N., C.N.P.</a></li>
        </ul>
      </div>
      <div>
        <h4>Call</h4>
        <ul>
          <li>Office <a href="tel:8479980010">847-998-0010</a></li>
          <li>Concierge <a href="tel:8478615566">847-861-5566</a></li>
          <li>Fax 847-998-1171</li>
        </ul>
        <div class="partner"><a href="https://specialdocs.com/" target="_blank" rel="noopener" aria-label="Specialdocs Consultants"><img src="assets/images/specialdocs.png" alt="Specialdocs Consultants"></a></div>
      </div>
    </div>
    <div class="legal">
      <span>&copy; <span data-year>2026</span> Glen Medical Associates. All rights reserved.</span>
      <span>In an emergency, call 911.</span>
    </div>
  </div>
</footer>
<script src="assets/main.js"></script>
</body>
</html>
"""


CURRENT = ' aria-current="page"'


def build():
    for name, (title, desc, key) in PAGES.items():
        nav = "\n".join(
            f'      <a href="{href}"{CURRENT if k == key else ""}>{label}</a>'
            for k, href, label in NAV if k != "home"
        )
        body = (SRC / name).read_text()
        (OUT / name).write_text(HEAD.format(title=title, desc=desc, nav=nav) + body + FOOT)
        print("built", name)


if __name__ == "__main__":
    build()
