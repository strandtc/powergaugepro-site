#!/usr/bin/env python3
"""Generate renders for the /for/designers persona page."""
import base64, json, os, sys, time, pathlib, urllib.request
import _env  # loads .env into os.environ

API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or ""
assert API_KEY, "Set GEMINI_API_KEY env var"
MODEL = "gemini-3-pro-image-preview"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"
OUT = pathlib.Path(__file__).parent.parent / "assets" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

PROMPTS = {
    "designer-studio": (
        "A cinematic over-the-shoulder shot of a graphic designer working at a professional design workstation at night. "
        "Dual widescreen monitors — the main monitor shows a sophisticated dashboard-design application with a canvas "
        "in the center displaying a half-built automotive dash layout (round gauges with chrome bezels, tach arcs, warning icons), "
        "left sidebar has a layers panel, right sidebar has property inputs, bottom has a color palette and asset library. "
        "The designer's hands hold a Wacom pen tablet. Cup of coffee, notebook with sketches. Warm orange accent lighting, "
        "creative studio aesthetic, dark walls. Photorealistic, 16:9 cinematic. No readable brand logos."
    ),
    "designer-earnings": (
        "A cinematic close-up of a laptop screen showing a professional 'Seller Dashboard' interface with a large "
        "earnings card reading '$4,287 this month', a line graph showing monthly revenue trending upward, "
        "a list of 8-10 layout product cards with thumbnail previews and individual sales counts ('127 sales', "
        "'84 sales', etc.), a withdraw-to-bank button, and a pending payout balance card. "
        "Dark UI with orange accent color. Coffee cup, a mechanical keyboard, warm studio lighting. "
        "Photorealistic, 16:9 cinematic. Subtle 'POWER GAUGE PRO' text in a top corner."
    ),
    "designer-showcase": (
        "A moody product beauty shot of a Power Gauge Pro dashboard displaying a stunning custom dashboard layout "
        "designed by an independent creator — bold typography, artistic color gradients, a creative composition of "
        "round gauges with carbon-fiber accents, a signature mark in the bottom corner reading 'by a designer'. "
        "The dash sits on a backlit pedestal in a dark gallery-like space with subtle orange accent lighting. "
        "The entire front face is one continuous smooth flat sheet of glass (no raised bezel), rounded corners, "
        "'POWER GAUGE PRO' wordmark in the bottom-right of the glass. Photorealistic, 16:9 cinematic."
    ),
}

def gen(name, prompt):
    out = OUT / f"{name}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {name}"); return
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE"]}
    }).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"}, method="POST")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                data = json.loads(r.read())
            for part in data["candidates"][0]["content"]["parts"]:
                if "inlineData" in part:
                    out.write_bytes(base64.b64decode(part["inlineData"]["data"]))
                    print(f"ok {name} {out.stat().st_size}B"); return
            print(f"no image: {name}"); return
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}"); time.sleep(4)

if __name__ == "__main__":
    names = sys.argv[1:] or list(PROMPTS)
    for n in names: gen(n, PROMPTS[n])
