#!/usr/bin/env python3
"""Generate dash-in-vehicle renders using the dash reference + a specific layout image.
Gemini gets two input images per request: the product shot (for geometry) and the layout (for on-screen content)."""
import base64, json, os, sys, time, pathlib, urllib.request
import _env  # loads .env into os.environ

API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or ""
assert API_KEY, "Set GEMINI_API_KEY env var"
MODEL = "gemini-3-pro-image-preview"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"
ROOT = pathlib.Path(__file__).parent.parent
OUT = ROOT / "assets" / "generated"
IMG = ROOT / "assets" / "img"
DASH_REF_B64 = base64.b64encode((IMG / "ref-dash-render.jpg").read_bytes()).decode()

def layout_b64(name):
    return base64.b64encode((IMG / "layouts" / f"{name}.jpg").read_bytes()).decode()

BASE = (
    "You will receive TWO reference images. "
    "IMAGE 1 is the Power Gauge Pro digital dashboard product — copy its geometry EXACTLY: "
    "same widescreen aspect ratio, same rounded corner radius, 'POWER GAUGE PRO' wordmark printed "
    "in the same bottom-right position, continuous flush edge-to-edge glass face (NO raised bezel, "
    "NO recessed screen, NO frame on the front — like a tablet). Matte black side edges only. "
    "IMAGE 2 is the layout to display ON THE DASH SCREEN — render that layout faithfully inside "
    "the dash glass, sized to fill it. Keep the layout's colors, gauge shapes, numbers, and typography. "
    "Composition: the dash must be clearly INSTALLED in the dashboard of the vehicle described below, "
    "with the vehicle's steering wheel prominently visible in the foreground at the bottom of the frame. "
    "Shot from the driver's seat looking forward. Photorealistic, cinematic, dramatic lighting, "
    "shallow depth of field, 16:9. No other text, no other logos. "
)

# (scene_name, layout_name, vehicle_prompt)
SCENES = [
    ("veh-resto-chrome", "carbon-sport",
     "A chrome-and-leather cockpit of a '68 Camaro SS restomod at golden hour. "
     "Big 3-spoke wood-rim steering wheel in the foreground. Brushed aluminum dash face surrounds the PGP. "
     "Warm interior ambient light. American muscle aesthetic."),

    ("veh-sxs-desert", "military-real",
     "Interior of a high-end side-by-side (Can-Am X3 / RZR Pro R style) in open desert at golden hour. "
     "A 4-spoke rally-style steering wheel with suede grip in the foreground, roll cage bars visible, "
     "dusty desert and dust cloud visible through the cage and out the front. Orange/blue late-afternoon light. "
     "The on-screen layout MUST match IMAGE 2 faithfully — a dark digital-camo background with olive/black pixel pattern, "
     "yellow/amber text 'Elev: 1056 FT', '78 °F', 'PRNDL' indicator at top with 'D' highlighted, '8v / 12v / 16v' battery strip, "
     "central MPH arc with 0 MPH large and 'HL' next to a digital odometer, yellow hexagonal frame shapes around gauges, "
     "RPM arc bottom-left with redline at 7-8, fuel gauge bottom-right with E/F and needle, oil PSI top-left, ECT °F top-right."),

    ("veh-baja-trophy", "race-data",
     "Interior of a Baja trophy truck cockpit mid-stage. Full roll cage, racing bucket seat, "
     "a suede racing steering wheel (removable quick-release hub) in the foreground. "
     "Through the polycarbonate windshield: dust, desert, motion blur on a whoops section. "
     "Harsh midday sun, lots of orange dust. Pure race car."),

    ("veh-supercar-night", "sporty-gradient",
     "Interior of a modern exotic supercar (McLaren-style, carbon-fiber and Alcantara) at night. "
     "A flat-bottom Alcantara steering wheel with red 12 o'clock stripe in the foreground. "
     "City lights streaking past through the windshield, cool blue tones, carbon interior, "
     "dramatic rim light from headlights reflecting off the windshield."),

    ("veh-boat-cockpit", "modern-gradient",
     "Interior helm of a modern performance center-console boat (30+ foot offshore). "
     "A stainless steel and black sport steering wheel in the foreground with a single throttle "
     "cluster to the right. Through the windshield: open water, wake streaking, golden hour. "
     "Marine aesthetic, weathered but premium."),

    ("veh-overland-truck", "hummer-ip",
     "Interior of a modern overland truck (Ford Raptor / Toyota Tacoma style) on a mountain trail. "
     "A modern 3-spoke leather steering wheel in the foreground. Roof rack visible above the windshield. "
     "Through the glass: a dirt switchback, pine trees, late-afternoon light. Earthy, utilitarian cockpit."),
]

# Dual-screen variant: two PGP dashes in one frame, different layouts
DUAL = [
    ("veh-overland-dual",
     "hummer-ip",              # layout on the INSTRUMENT CLUSTER (behind the wheel)
     "hummer-console-5",       # layout on the CENTER CONSOLE screen
     "Interior of a modern overland truck (Hummer EV / Raptor-style) on a dirt mountain switchback at golden hour. "
     "A 3-spoke leather steering wheel in the foreground bottom-center. "
     "COMPOSITION REQUIREMENT: TWO separate PGP digital dashes are visible in this frame. "
     "DASH A sits behind the steering wheel as the instrument cluster — 16:9 widescreen aspect, "
     "same PGP product (continuous smooth glass face, POWER GAUGE PRO bottom-right), displays the layout from IMAGE 2 "
     "(dark topographic background with central MPH arc, PRNDL indicator, side bar gauges in blue/orange). "
     "DASH B sits in the center console area to the right of the steering column — ANOTHER 16:9 PGP display, "
     "mounted angled slightly toward the driver, showing the layout from IMAGE 3 "
     "(CTIS tire-pressure control interface with a top-down truck illustration in the center, orange tire highlights, "
     "'FRONT PRESSURE 30 PSI' and 'REAR PRESSURE 30 PSI' cards with target sliders on the right, "
     "'Auto / Manual' mode toggle on the left). "
     "Both dashes show their layouts clearly and legibly. Through the windshield: mountain switchback, pine trees, "
     "late-afternoon sun. Earthy, utilitarian cockpit. 16:9 cinematic."),
]

def gen(scene, layout, vehicle):
    out = OUT / f"{scene}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {scene}"); return
    prompt = BASE + "\nVEHICLE CONTEXT: " + vehicle
    body = json.dumps({
        "contents": [{"parts": [
            {"inlineData": {"mimeType": "image/jpeg", "data": DASH_REF_B64}},
            {"inlineData": {"mimeType": "image/jpeg", "data": layout_b64(layout)}},
            {"text": prompt},
        ]}],
        "generationConfig": {"responseModalities": ["IMAGE"]}
    }).encode()
    req = urllib.request.Request(URL, data=body,
                                 headers={"Content-Type": "application/json"}, method="POST")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                data = json.loads(r.read())
            for part in data["candidates"][0]["content"]["parts"]:
                if "inlineData" in part:
                    out.write_bytes(base64.b64decode(part["inlineData"]["data"]))
                    print(f"ok {scene} {out.stat().st_size}B"); return
            print(f"no image for {scene}: {json.dumps(data)[:300]}"); return
        except Exception as e:
            print(f"retry {scene} ({attempt+1}): {e}"); time.sleep(4)
    print(f"FAILED {scene}")

def gen_dual(scene, layout_a, layout_b, vehicle):
    out = OUT / f"{scene}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {scene}"); return
    prompt = BASE + "\nVEHICLE CONTEXT: " + vehicle
    body = json.dumps({
        "contents": [{"parts": [
            {"inlineData": {"mimeType": "image/jpeg", "data": DASH_REF_B64}},
            {"inlineData": {"mimeType": "image/jpeg", "data": layout_b64(layout_a)}},
            {"inlineData": {"mimeType": "image/jpeg", "data": layout_b64(layout_b)}},
            {"text": prompt},
        ]}],
        "generationConfig": {"responseModalities": ["IMAGE"]}
    }).encode()
    req = urllib.request.Request(URL, data=body,
                                 headers={"Content-Type": "application/json"}, method="POST")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                data = json.loads(r.read())
            for part in data["candidates"][0]["content"]["parts"]:
                if "inlineData" in part:
                    out.write_bytes(base64.b64decode(part["inlineData"]["data"]))
                    print(f"ok {scene} {out.stat().st_size}B"); return
            print(f"no image for {scene}: {json.dumps(data)[:300]}"); return
        except Exception as e:
            print(f"retry {scene} ({attempt+1}): {e}"); time.sleep(4)
    print(f"FAILED {scene}")

if __name__ == "__main__":
    want = sys.argv[1:]
    for name, layout, v in SCENES:
        if want and name not in want: continue
        gen(name, layout, v)
    for name, la, lb, v in DUAL:
        if want and name not in want: continue
        gen_dual(name, la, lb, v)
