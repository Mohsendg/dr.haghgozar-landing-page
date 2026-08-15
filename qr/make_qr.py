"""Generate the printed QR for the Dr. Haghgozar landing page.

Error correction is set to H (30% recoverable) because the code will be printed
on cards that get handled, folded and smudged, and may carry a centre logo later.
Petrol is the brand's primary; it stays well inside the contrast a scanner needs
against the ivory background.
"""
import pathlib
import segno

# GitHub Pages, NOT the Cloudflare workers.dev deployment. Every patient of this
# clinic is inside Iran, and workers.dev is filtered there: tested on an Iranian
# phone with no VPN it returns "this site can't be reached". github.io opens
# normally on the same connection. Reachability beats the scan analytics that
# Cloudflare would have given us. Do not point this at a free subdomain of
# workers.dev / pages.dev / vercel.app / netlify.app, they are all filtered.
URL = "https://mohsendg.github.io/dr.haghgozar-landing-page/"
PETROL = "#0E4C4A"
IVORY = "#FAF8F5"

out = pathlib.Path(__file__).parent

qr = segno.make(URL, error="h")
print(f"version: {qr.version}  error: {qr.error}  modules: {qr.symbol_size(1)[0]}")

# Vector, for print. scale is in points here; the SVG is resolution independent.
qr.save(out / "qr-drhaghgozar.svg", scale=10, border=4,
        dark=PETROL, light=IVORY)

# Same again on transparent ground, for placing over artwork.
qr.save(out / "qr-drhaghgozar-transparent.svg", scale=10, border=4,
        dark=PETROL, light=None)

# Pure black on white, the safest possible target for cheap print runs.
qr.save(out / "qr-drhaghgozar-black.svg", scale=10, border=4,
        dark="#000000", light="#FFFFFF")

# High resolution raster for anyone who cannot place an SVG.
qr.save(out / "qr-drhaghgozar.png", scale=40, border=4,
        dark=PETROL, light=IVORY)

for f in sorted(out.iterdir()):
    print(f"{f.name:38} {f.stat().st_size:>8,} bytes")
