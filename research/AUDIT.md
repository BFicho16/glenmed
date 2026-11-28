# GlenMed.com — Content Audit

Captured 2026-11-27 from https://glenmed.com (WordPress 7.1.5, Divi theme, Google Analytics via gtag).
Raw HTML of every page, the WordPress pages/media JSON, and all 34 images the live site uses are saved beside this file:

- `raw/` — page HTML (`home`, `concierge-benefits`, `insurance`, `contact`, `thomas-ficho`, `videsha-kulkarni`, `rebecca-romano`), `pages.json`, `media.json` (88 uploads in the library)
- `current-site-images/` — every image referenced on a live page, plus `urls.txt`

## The practice

- **Name:** Glen Medical Associates
- **What:** Internal medicine / primary care with a focus on prevention, in Glenview, Illinois ("on the Glen")
- **Address:** 2550 Compass Road, Suite C-D, Glenview, IL 60026 (Glen Professional Buildings, Bldg B)
- **Office phone:** 847-998-0010
- **Concierge inquiries:** 847-861-5566
- **Office fax:** 847-998-1171
- **Map:** https://maps.app.goo.gl/cAQ7AvKThAqeJ33d7 (Google embed lat 42.098973, lng -87.821508)
- **Concierge Membership Portal:** https://drthomasficho.hint.com/login/request (Hint Health)
- **Concierge partner:** Specialdocs Consultants — https://specialdocs.com (logo shown site-wide)
- **Records:** Epic, the NorthShore University HealthSystem community record (since Feb 2005)
- **In-office tools:** Epic EMR, DXA bone density, body composition scanning, indirect calorimetry (resting metabolic rate), electrocardiograms, pulmonary function testing
- **Hours:** not listed anywhere on the site
- **Email / contact form:** none on the site

## Providers (three, not two)

The site has two physicians and one nurse practitioner.

**Thomas Ficho, M.D., Ph.D.** — Concierge Internal Medicine. Grew up in Lincolnwood (Niles West HS). BS Biology, University of Denver; Masters and Doctorate in Immunology, University of Illinois Medical School; postdoctoral fellow at Rush; M.D. Northwestern University. Three-year internal medicine residency plus a year as chief medical resident at Evanston Hospital. Board-certified in internal medicine. Senior Attending Physician, NorthShore University Health System. In private practice since 1985, "not beholding to any larger entity." Interests: longevity, metabolic and cardiac risk reduction, keeping patients out of the health care system. Computers in medicine since 1997: president of Orchard Medical Group, alpha/beta team for a Siemens Health Systems EMR, Siemens Physician Advisory Panel three years, Siemens EMR through Jan 2005, Epic since Feb 2005. Personal: married, four children, six grandchildren; certified private pilot (no longer flies), trout fisherman, snow skier, makes stained glass lamps and windows. Since January 13, 2025 he sees concierge patients only.

**Videsha Kulkarni, M.D.** — Internal Medicine (traditional model). Born and raised in Michigan. BS cellular and molecular biology, University of Michigan, 1993. Wayne State University Medical School, 1997, with high distinction and Alpha Omega Alpha. Internal medicine residency, Northwestern University, Chicago; private practice affiliated with Northwestern. Clinician educator, Division of General Internal Medicine, University of Colorado (Denver), three years teaching residents and students. Joined Glen Medical Associates in 2005. Enjoys the North Shore, raising a family, wellness and chronic-disease prevention.

**Rebecca Romano, A.P.N., C.N.P.** — Family Nurse Practitioner (traditional model). Board-certified FNP, credentialed by the American Nurses Credentialing Center. BSN Bradley University 2015; MSN Lewis University 2021. Medical/Cardiac ICU at Lutheran General Hospital, then Medical ICU at Northwestern Memorial Hospital. At Glen Medical Associates since April 2023. Cannot participate in HMO programs (insurance company regulations). Personal: lives in the northwest suburbs with her husband, daughter and golden-doodle puppy; travel, long walks, friends and family.

## Page-by-page content

**Home** — Welcome; primary care with a focus on prevention; customized approach; in-office tools; announcement that Dr. Ficho went concierge-only on January 13, 2025 while Dr. Kulkarni and Rebecca Romano continue in the traditional model within the same practice; "What is Concierge Medicine?" (personal care, prompt visits, census reduced 75%, same- or next-day visits, more time, dementia/Alzheimer's risk testing, annual fee).

**Concierge Benefits** — Direct communication with Dr. Ficho or his assistant in business hours (dedicated number, cell call/text, cell and personal email shared with all concierge patients); personal cell for after-hours urgent problems, goal of fewer ER/urgent care visits; email for non-urgent questions, usually answered within 24 hours, portal for secure messages; little or no waiting, 30-minute regular visits and 90-minute Comprehensive Annual Health Assessments (twice a typical practice); extended hours by reasonable accommodation; preventive medicine and wellness.

**Insurance** — Contracted plans: Aetna PPO/POS; Blue Cross PPO; Coventry / Personal Care / First Health – PPO, POS; Cigna / Great West – PPO, POS; HFN PPO; Medicare; Multiplan/PHCS/Beech Street/PPO Next PPO; NorthShore Employee all non-HMO plans; Unicare PPO; United Healthcare PPO (no Core, Compass, Navigate, or Medicare Advantage plans). Concierge Q&A: you still need insurance; Dr. Ficho bills commercial insurance and Medicare for visits and procedures; the fee is not insurance; keep PPO/Medicare/FSA/HSA; HMO patients cannot join a concierge practice; co-pays collected at time of service; in-network referrals; office files Medicare and supplemental claims; uncovered visit fees are the patient's; no insurer covers the annual fee.

**Contact** — Address, phones, fax, map, office exterior and interior photos.

## Problems found on the current site

1. **Out-of-date announcement.** "Beginning January 13, 2025…" is still written in the future tense nearly two years later.
2. **Vague, dated claim.** "This study has just been FDA-approved and will likely become available in the next several months" — no test is named and the timing is stale. Needs the doctor to confirm what to say (left out of the redesign until confirmed).
3. **Typos:** "ba able" (home), "Glen Medcial" (contact meta), "providesr" (insurance meta), "Stethascope"/"More_Tiime" (file names).
4. **Kulkarni dates don't add up.** Medical school graduation and residency completion are both listed as 1997; residency almost certainly finished around 2000. Confirm with her.
5. **Mixed voice.** Concierge page switches between "me / my" and "he / Dr. Ficho".
6. **No office hours, no contact form, no email, no new-patient instructions, no patient portal link** for traditional patients (only the concierge Hint portal).
7. **Concierge fee not stated** and no "how to enroll" steps.
8. **Hard to tell the two care models apart** — concierge vs. traditional is explained only on the home page in prose.
9. **Kulkarni page content stored as raw Divi shortcodes** in the CMS, making it fragile to edit.
10. **Leftover WordPress "Sample Page"** still published, 88 media uploads with mostly unused stock images, and the RSS/comment feeds exposed for a site with no posts.
11. **Stock photos** dominate; the real team photo in front of the building (`3providersver31.jpg`) is used only once.

## Open questions for the practice

- Office hours, and holiday/closure policy
- Concierge annual fee and enrollment steps; is the program accepting new members?
- Is Dr. Kulkarni / Rebecca Romano accepting new patients?
- Portal for traditional patients (NorthShore MyChart?) and whether to link it
- Which dementia / Alzheimer's risk test is meant, and whether to keep that paragraph
- Kulkarni residency completion year
- Preferred photos and any new photography
