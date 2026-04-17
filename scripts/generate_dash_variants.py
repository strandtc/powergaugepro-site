#!/usr/bin/env python3
"""Generate environment/vehicle variants of the PGP dash using the ref render as input image."""
import base64, json, os, sys, time, pathlib, urllib.request
import _env  # loads .env into os.environ

API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or ""
assert API_KEY, "Set GEMINI_API_KEY env var"
MODEL = "gemini-3-pro-image-preview"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"
ROOT = pathlib.Path(__file__).parent.parent
OUT = ROOT / "assets" / "generated"
OUT.mkdir(parents=True, exist_ok=True)
REF = ROOT / "assets" / "img" / "ref-dash-render.jpg"
REF_B64 = base64.b64encode(REF.read_bytes()).decode()

BASE = (
    "Use the Power Gauge Pro digital dashboard in the reference image as the product. "
    "Keep EXACTLY the same widescreen aspect ratio, black bezel thickness, rounded corners, "
    "and the 'POWER GAUGE PRO' text/logo on the bottom bezel. The dash must look like the same "
    "physical product. You may change what is shown on the screen and the environment behind it. "
    "Photorealistic, cinematic, 16:9, no other text or logos. "
)

ELEMENTS = (
    "Use the Power Gauge Pro digital dashboard in the reference image as the product. "
    "CRITICAL PRODUCT DETAIL: the ENTIRE FRONT FACE IS ONE CONTINUOUS SMOOTH FLAT SHEET OF GLASS, "
    "edge-to-edge like a modern smartphone or tablet — there is NO raised bezel, NO recessed screen, "
    "NO step between the screen and the surround. The 'POWER GAUGE PRO' text is printed UNDER the glass "
    "along the bottom (like a tablet bezel area), still on the same flush glass plane. Rounded corners. "
    "Matte-black edges on the sides only (never a frame on the front). "
    "The DASH is the hero of the shot — extreme close-up, product-photography style — with weather "
    "elements physically ON the smooth glass surface. Weather sits on a single flat pane, not in a recessed trough. "
    "Photorealistic, cinematic, dramatic rim light, shallow depth of field, 16:9, no other text or logos. "
)

VARIANTS = {
    "dash-muscle": BASE + "The dash is INSTALLED INTO the actual dashboard of a '69 Camaro restomod. The factory dash face and trim surround the unit flush on all four sides as if it's a factory gauge cluster. A classic 3-spoke steering wheel is prominently visible at the bottom of the frame in front of the dash. Dark leather, chrome steering column, center console, warm ambient glow from interior lights, moody night motorsport photography. Shot from the driver's seat looking toward the dash. On-screen: a classic round-style analog gauge layout with speedometer and tachometer in white and red on black.",
    # Weather elements physically on the dash (hero shots)
    "dash-rain-on": ELEMENTS + "Heavy rain droplets beaded all over the glass face of the dash and pooling on the bezel. Water streaks running down the screen. A stormy dark-grey background with streaks of rain. Cold blue-grey tones. On-screen: a track layout still visible through the water, tach arc in orange glowing through the droplets.",
    "dash-snow-on": ELEMENTS + "Fresh powder snow piled on the top bezel and lightly dusted across the screen face. A few snowflakes frozen on the glass. Cool blue winter mountain background in soft bokeh. Cold cinematic tones. On-screen: an overland layout with heading and elevation visible through the snow.",
    "dash-sand-on": ELEMENTS + "Fine desert sand dusted across the bezel and streaking off the surface in a golden sandstorm. Some grains caught in motion. Warm orange-and-brown background of a desert dust storm in soft bokeh. Harsh golden-hour light. On-screen: an off-road layout with compass and inclinometers visible through the haze.",
    "dash-mud-on": ELEMENTS + "HARD CONSTRAINT: the product geometry, aspect ratio, logo placement, rounded corners, and matte side edges MUST match the reference image pixel-for-pixel — do not invent a different shape or reposition the 'POWER GAUGE PRO' wordmark. Only paint mud onto the glass. Thick brown mud splatter lands on the top-left quarter of the continuous glass face and drips downward in a few streaks across the flat surface. The bottom-right half of the glass stays clean, showing a rally-style gauge layout with pace notes. Dark moody forest stage background in soft bokeh. Cool green tones, dramatic side light.",
    "dash-dust-on": ELEMENTS + "Fine dust coated on the bezel and streaked by a finger-swipe across the screen. Sunbeams with volumetric dust motes catching the light behind the dash. Warm beige and orange tones. Off-road truck cabin visible in dark bokeh. On-screen: a visible off-road layout under a light dust film.",
    "dash-heat-on": ELEMENTS + "HARD CONSTRAINT: the product geometry, widescreen aspect ratio, rounded corner radius, logo placement, and matte side edges MUST match the reference image pixel-for-pixel. Do not invent a different shape, do not prop it up on a tray, do not make it a standalone tablet. It's the same PGP dash, mounted horizontally in the frame, at the same proportions as the reference. Only the environment, heat effects, and on-screen content change. Heat shimmer distortion rising off a black desert asphalt background behind the dash. Golden-hour sun flare. On-screen: a clean overland layout showing a large outside-temperature reading 'OUTSIDE 118°F' as a normal telemetry value alongside voltage and coolant — NO warning overlays, NO error messages, NO red alert banners, NO 'CABIN TEMP HIGH' text. Everything in standard white and orange gauge colors.",
    "dash-offroad-sand": BASE + "Mount the dash in the cockpit of a high-end Baja prerunner truck kicking up dust on a desert trail at golden hour, motion blur on the dust outside the windshield, sun flare coming through the glass, orange sand tones. On-screen: an off-road layout with compass, pitch, roll, tire pressures, and a trail-cam view.",
    "dash-rally-wet": BASE + "Mount the dash in a rally car cockpit during a rain stage, water droplets on the windshield, wipers active, moody green forest stage visible through the glass, cold blue tones. On-screen: a rally timing layout with pace notes, stage time, and split delta in big white-and-orange numbers.",
    "dash-snow": BASE + "Mount the dash in an overland truck on a snowy mountain pass at dusk, snow flurries in the air beyond the windshield, cool blue ambient light. On-screen: an overland layout with heading, elevation, exterior temp (14°F), cabin temp, battery voltage, and a trail-map.",
    "dash-drag": BASE + "Mount the dash in a drag car cockpit pointed down a lit drag strip at night, christmas-tree staging lights visible far in the background, tire smoke, deep dark interior, dramatic rim light. On-screen: a drag racing layout with large MPH, 60-ft time, 1/4-mile time, and a predictive launch indicator in bold orange and white.",
    "dash-track": BASE + "Mount the dash in a modern track car cockpit mid-corner on a road course at golden hour, motion-blurred curbs visible through the windshield, roll cage bars in view. On-screen: a track layout with a large tach arc, gear, speed, coolant, oil pressure, and last-lap time in red and orange accents.",
    # Environment beauty shots with the dash as hero:
    "dash-hero-sand": BASE + "Product beauty shot: the dash floating prominently in the center of the frame, set against a wide dust storm over a desert lake bed at golden hour, warm orange sky, dust particles catching the light. On-screen: an off-road layout with pitch/roll and compass.",
    "dash-hero-water": BASE + "Product beauty shot: the dash in the center of the frame with water droplets on its surface, set against a wet pit-lane at night with reflective puddles and neon-orange pit lights. On-screen: a track layout with orange tach arc and white numerals.",
}

def gen(name, prompt):
    out = OUT / f"{name}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {name}"); return
    body = json.dumps({
        "contents": [{"parts": [
            {"inlineData": {"mimeType": "image/jpeg", "data": REF_B64}},
            {"text": prompt},
        ]}],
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
            print(f"no image: {name} · {json.dumps(data)[:400]}"); return
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}"); time.sleep(4)
    print(f"FAILED {name}")

if __name__ == "__main__":
    names = sys.argv[1:] or list(VARIANTS)
    for n in names:
        gen(n, VARIANTS[n])
