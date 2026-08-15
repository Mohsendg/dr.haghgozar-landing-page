"""Generate the printed QR for the Dr. Haghgozar landing page.

Error correction is set to H (30% recoverable) because the code will be printed
on cards that get handled, folded and smudged, and may carry a centre logo later.
Petrol is the brand's primary; it stays well inside the contrast a scanner needs
against the ivory background.
"""
import pathlib
import segno

# Cloudflare Workers, not the GitHub Pages mirror: Cloudflare gives the clinic
# scan analytics, which Pages does not. Both serve identical content.
URL = "https://dr-haghgozar-landing-page.dg1361.workers.dev/"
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
