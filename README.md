# Dr. Haghgozar · QR landing page

A single self-contained page for the printed QR code (business card, clinic
signage, post-op leaflet). A patient scans, lands here, and gets every way to
reach the clinic in one tap: call either line, WhatsApp, Instagram, and
directions to the Elahieh office.

English only (`lang="en" dir="ltr"`). No build step, no JavaScript, no
dependencies. Open `index.html` in a browser, or serve the folder.

```
index.html      the page
styles.css      design system entry point, imports the four token files
tokens/         colors, typography, spacing, fonts
media/          the surgeon's portrait
```

Colors, type, spacing, radii and shadows all come from the design system tokens,
so the page cannot drift off brand. These files are copied from the parent
"Clinic Design System (Modern Clinical)" project; re-copy `styles.css` and
`tokens/` if the system changes.

## Deploying

GitHub Pages serves this repo as is. Settings, Pages, Deploy from branch `main`,
folder `/ (root)`. The page will be live at
`https://mohsendg.github.io/dr.haghgozar-landing-page/`.

Generate the QR only once the final URL is settled. A printed card cannot be
edited afterwards, and a short, stable URL scans faster and from further away.

## Still open

| What | Where | Needs |
|---|---|---|
| Website row | `id="row-website"`, currently commented out | the clinic's real domain, then uncomment the block |
| Dey Hospital directions | schedule row, text only | the Google Maps pin for the hospital clinic, then add an address row like the Elahieh one |

The website row is commented out rather than left pointing somewhere wrong: a
dead link on a page reached by QR is worse than one fewer row. The Dey Hospital
location appears in the schedule but has no directions link for the same reason.

## Contact details in the page

Confirmed by the clinic:

| Channel | Number | Link |
|---|---|---|
| Phone, line 1 | `0933 127 2929` | `tel:+989331272929` |
| Phone, line 2 | `0999 127 8080` | `tel:+989991278080` |
| WhatsApp | `0999 127 8080` | `wa.me/989991278080` |

Numbers display in international form because the page is English; the `tel:`
links carry the country code so they dial correctly from inside and outside Iran.

The Google Maps link points at the clinic's real listing, "Dr. Haghgozar" at
`35.785855, 51.4246999`, with the session parameters Google appends on copy
(`entry`, `g_ep`, `authuser`) stripped, since those expire.

## Consultation schedule

| Days | Location |
|---|---|
| Saturday, Tuesday | Elahieh office |
| Sunday, Thursday | Dey Hospital clinic |

Only days were supplied, no times, so the page states that appointments are
arranged by phone rather than inventing opening hours. The embedded map shows
the Elahieh office and is captioned as such, so it is not mistaken for the
hospital.

## Mock data that must not come back

Three details were invented when the design system was built from a spec that
carried no real clinic data. They are removed here, but all three are still live
in the parent project's `ui_kits/clinic_website/lib.jsx` and will mislead
patients if that site ships unchanged:

- landline `+98 21 2621 1845`, not a real number
- opening hours `Sat to Thu, 09:00 to 18:00`, contradicted by the real schedule
- street detail `Building 9, Unit 18`, uncorroborated

`Tehran · Elahieh` is kept because two independent sources agree on it: the
clinic's own schedule graphic and the Google Maps pin.
