#!/usr/bin/env python3
"""Generate motorsport-themed marketing images via Nano Banana Pro (gemini-3-pro-image-preview)."""
import base64, json, os, sys, time, pathlib, urllib.request
import _env  # loads .env into os.environ

API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or ""
assert API_KEY, "Set GEMINI_API_KEY env var"
MODEL = "gemini-3-pro-image-preview"  # Nano Banana Pro — top-tier image model
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"
OUT = pathlib.Path(__file__).parent.parent / "assets" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

PROMPTS = {
    "hero-bg": "Ultra-wide cinematic hero shot: a menacing pro-touring muscle car at night on a wet racetrack, glossy carbon fiber hood, burning red-orange taillights streaks, heavy atmospheric fog with volumetric lighting, deep shadows and dramatic rim lighting, moody motorsport aesthetic, shot on Arri Alexa, ultra-detailed, 21:9 cinematic, dark charcoal and orange palette, pit-lane lights, no text, no logo",
    "carbon-texture": "Seamless woven carbon fiber twill texture photographed flat, close-up macro, subtle red glossy highlight from top-left, deep black weave, photorealistic, high contrast, no text",
    "race-track": "Aerial drone shot of an empty road course race track at golden hour, asphalt with painted curbs red-white and white-black, tire marks, dramatic long shadows, cinematic, no text, no cars",
    "sparks-metal": "Macro of orange sparks flying off brushed metal, dark background, dramatic motion blur, cinematic, no text",
    "offroad-dash": "First-person POV through the windshield of an off-road truck flying over a dusty desert trail at sunset, motion blur on dust clouds, steering wheel visible at the bottom, cinematic motorsport photography, dramatic orange and teal tones, no text",
    "drag-strip": "Long exposure of a drag strip at night with christmas-tree staging lights glowing red yellow green, empty asphalt strip, dramatic perspective, cinematic, no text, no cars",
    "pit-crew": "Silhouetted pit crew around a race car under bright pit lights in a dark garage, sparks, tools, action shot, cinematic, dramatic orange rim light, no visible text, no logos",
    "grid-bg": "Dark geometric technical background: subtle orange hex grid pattern over near-black carbon texture, engineering blueprint vibes, very subtle, high-end tech product aesthetic, seamless, no text",
    "dash-closeup": "Extreme macro close up of a premium digital racing dashboard display glowing in a dark cockpit, showing abstract glowing orange and white tachometer arcs, shallow depth of field, photorealistic, cinematic, no readable text",
    "mountain-road": "Aerial shot of a classic muscle car driving a winding mountain road at dawn, moody fog in the valleys, cinematic color grade, cool shadows warm highlights, motorsport photography, no text",
    # New hero backgrounds for inner pages:
    "hero-compat": "Cinematic macro shot of a chrome automotive ECU connector with orange woven wires plugged in, dark moody lighting with heavy bokeh, technical engineering aesthetic, orange accent highlights, photorealistic, 21:9, no text",
    "hero-customize": "Cinematic close-up of a race engineer's hands working on a glowing tablet with holographic dashboard layout UI hovering above it in a dark pit garage, moody volumetric light, orange HUD accents, cyber motorsport vibe, photorealistic, 21:9, no readable text",
    "hero-gallery": "Wide cinematic lineup of different high-performance vehicles at golden hour on an airfield — a muscle car, a rally truck, a restomod coupe, a track car — deep shadows, dramatic rim light, moody motorsport photography, 21:9, no text, no visible logos",
    "hero-contact": "Dark moody overhead shot of a motorsport engineering workbench with a digital dashboard unit, multimeter, wrenches, wiring harness, laid out in flat-lay composition, dramatic spotlight, orange accents, photorealistic, 21:9, no readable text",
    "studio-bg": "Futuristic dark motorsport pit garage environment with glowing orange accent light strips, deep perspective vanishing into fog, no humans, no cars, just atmosphere, cinematic wide 21:9, photorealistic",
}

def gen(name, prompt):
    out = OUT / f"{name}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {name}"); return
    body = json.dumps({
        "contents": [{"parts":[{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE"]}
    }).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type":"application/json"}, method="POST")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.loads(r.read())
            for part in data["candidates"][0]["content"]["parts"]:
                if "inlineData" in part:
                    out.write_bytes(base64.b64decode(part["inlineData"]["data"]))
                    print(f"ok {name} {out.stat().st_size}B"); return
            print(f"no image in response for {name}: {json.dumps(data)[:400]}"); return
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}"); time.sleep(3)
    print(f"FAILED {name}")

if __name__ == "__main__":
    names = sys.argv[1:] or list(PROMPTS)
    for n in names:
        gen(n, PROMPTS[n])
