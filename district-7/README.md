> **AI-ASSISTED DRAFT, REMOVE AFTER HUMAN REVIEW**

# District 7 family page (Schools Pilot)

Public-facing page for families and heads of household at Community School District 7 (Bronx) partner schools.

- `index.html` (English) and `es.html` (Spanish): the built pages. Each links to the other.
- `src/page.html` and `src/page.es.html`: edit these, then run `python3 build.py`. Change both pages together so they stay in sync.
- `styles.css`: shared styles for both pages.
- `python3 build.py --preview DIR`: also writes single-file previews (fonts and images built in) for sharing or review.
- `src/icons.json`: static SVGs pre-rendered from the Anthos|Home brand icon set.
- `assets/`: logo and asterisk files taken from the V3 parent flyers.
- `fonts/`: Champ and Riforma LL brand fonts. Confirm the web-font license before this goes on a public site.

## Images
No participant photos on this page for now. Use only the logo, asterisks and brand icons. Do not add participant photos until web-use consent is confirmed.

## Spanish
The Spanish page is an AI-assisted translation. It reuses wording from the V2 Family Checklist (Spanish side). A qualified Spanish-speaking reviewer should check it before publishing. Team and role names (Referral Coordination Team, Tenant Coordination Specialist, Aftercare) stay in English with a short Spanish explanation, matching the checklist.

## Sources
V3 parent flyers (split, text, photo), V2 Family Checklist, School Referral Guide, V5 Workflow Packet, V2 Engagement Plan, D7 district and PS 154 decks.

## Sign-off
To clear the draft flag, delete the `.draft-banner` element and the HTML comment in `src/page.html`, rebuild, and remove the line at the top of this file.
