#!/usr/bin/env python3
"""Generate feature-page renders via Nano Banana Pro."""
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

BASE_DASH = (
    "Use the Power Gauge Pro digital dashboard in the reference image as the product. "
    "Match its geometry EXACTLY: same widescreen 16:9 aspect ratio, same rounded corners, "
    "'POWER GAUGE PRO' wordmark printed in the same bottom-right position, "
    "continuous flush edge-to-edge glass face (NO raised bezel, NO recessed screen), "
    "matte black side edges only. Photorealistic, cinematic, 16:9. "
    "No other text or logos beyond those specified. "
)

MEDIA = {
    "media-carplay-maps": BASE_DASH + "Mount the dash in the dashboard of a modern pro-touring muscle car cockpit, "
        "driver's POV, 3-spoke leather steering wheel visible at the bottom. On the glass, the dash is running "
        "Apple CarPlay with Apple Maps prominently displayed — a winding highway route in dark-mode with "
        "turquoise route line, clear street names, a glass-blue map background, upcoming turn indicator in the top left, "
        "ETA in the top right. CarPlay's white side-dock icons visible on the left edge (home, phone, music). "
        "Warm golden-hour light through the windshield. Photorealistic.",

    "media-androidauto-split": BASE_DASH + "Mount the dash in an overland truck interior, driver's POV, leather 3-spoke wheel. "
        "On the glass, Android Auto is running in split view — left two-thirds shows Google Maps navigation with a "
        "blue route line on a satellite-hybrid view and upcoming turn card at top, right third shows Spotify "
        "with a 'Now Playing' card, album art, song title 'Highway Tune', artist name, and playback controls. "
        "Mountain road visible through the windshield at dusk. Cool cinematic color grade.",

    "media-spotify-hero": BASE_DASH + "Beauty shot: the dash mounted in a dark cockpit, the entire glass face filled with "
        "a Spotify 'Now Playing' UI — large album artwork on the left, track title, artist name, progress bar with "
        "elapsed and remaining time, previous / play-pause / next controls, and a small queue preview at the bottom. "
        "Subtle pit-lane lighting from behind. Moody, upscale.",

    "media-call": BASE_DASH + "The dash shows an incoming-call interface — a large circular contact photo in the center, "
        "'Incoming Call' text, a name 'Crew Chief', large green accept and red decline buttons below. Through the "
        "windshield: a track day paddock at morning. Warm light.",

    "analytics-live": BASE_DASH + "Mount the dash in a track-car cockpit, driver's POV with a suede racing wheel at the bottom. "
        "The glass shows a telemetry-rich layout: a central orange tach arc with a BIG RPM number, a live line-graph of "
        "throttle-brake-steering over the last 10 seconds at the top, a lap-delta bar at the bottom (+0.23s in red), "
        "sector split cards on the right (S1 / S2 / S3), and a small live G-force dot on a traction-circle at the left. "
        "Through the windshield: the Nürburgring-style road course in motion blur, golden-hour light.",

    "analytics-lab": "A cinematic shot of a motorsport engineer's laptop on a desk in a dimly lit race paddock, the screen "
        "showing a sophisticated post-race telemetry analysis application with multiple synchronized line graphs "
        "(speed, RPM, throttle, brake, steering angle, g-force), a track map with colored speed-gradient overlay, "
        "and a lap comparison timeline at the bottom. Coffee, notebook, headphones in soft bokeh. Dark professional UI "
        "with orange accent color. Photorealistic, 16:9 cinematic. No readable brand names other than 'POWER GAUGE PRO' "
        "subtly in the corner of the app.",

    "fleet-overhead": "A wide aerial drone shot of a motorsport paddock at golden hour with a diverse fleet of vehicles "
        "neatly parked in formation: a Baja trophy truck, a side-by-side, a restomod muscle car, an overland truck, "
        "a race-prepped sedan, a classic pickup, and a performance boat on a trailer. Each vehicle visibly has a "
        "glowing digital dashboard screen through its windshield. Cinematic, dramatic long shadows, warm tones, "
        "paddock infrastructure in soft bokeh. No visible text.",

    "fleet-command": "A cinematic shot of a motorsport team manager at an ops desk in a professional race trailer at night, "
        "viewing a wall-mounted widescreen monitor that shows a fleet management dashboard — a world map pinned with "
        "vehicle locations, a list of vehicles with live telemetry status indicators (online, idle, alert), "
        "firmware version columns, and an alerts panel on the right. Dark UI with orange accents. Warm glow from the "
        "monitor reflecting on the manager. Photorealistic, 16:9. No readable brand names.",
}

def gen_with_ref(name, prompt):
    out = OUT / f"{name}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {name}"); return
    body = json.dumps({
        "contents": [{"parts": [
            {"inlineData": {"mimeType": "image/jpeg", "data": DASH_REF_B64}},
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
            print(f"no image for {name}: {json.dumps(data)[:300]}"); return
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}"); time.sleep(4)
    print(f"FAILED {name}")

def gen_no_ref(name, prompt):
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
            print(f"no image for {name}: {json.dumps(data)[:300]}"); return
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}"); time.sleep(4)
    print(f"FAILED {name}")

if __name__ == "__main__":
    want = sys.argv[1:]
    # Dash-based renders (use reference)
    dash_based = ["media-carplay-maps", "media-androidauto-split", "media-spotify-hero", "media-call", "analytics-live"]
    for name in dash_based:
        if want and name not in want: continue
        gen_with_ref(name, MEDIA[name])
    # Non-dash renders (ambient scenes / UI screens)
    scene_based = ["analytics-lab", "fleet-overhead", "fleet-command"]
    for name in scene_based:
        if want and name not in want: continue
        gen_no_ref(name, MEDIA[name])
