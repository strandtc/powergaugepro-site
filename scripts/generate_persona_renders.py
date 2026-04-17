#!/usr/bin/env python3
"""Generate unique dash-in-vehicle renders for each persona landing page."""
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
    "You will receive TWO OR THREE reference images. "
    "IMAGE 1 is the Power Gauge Pro digital dashboard product — match its geometry EXACTLY: "
    "same widescreen 16:9 aspect ratio, same rounded corner radius, 'POWER GAUGE PRO' wordmark "
    "printed in the same bottom-right position, continuous flush edge-to-edge glass face (NO raised bezel, "
    "NO recessed screen, NO frame on the front — like a tablet). Matte black side edges only. "
    "If an additional image is provided, it is the layout to display ON THE DASH SCREEN — render it faithfully. "
    "Composition: the dash must be clearly INSTALLED in the dashboard of the vehicle described, "
    "with the vehicle's steering wheel prominently visible in the foreground. "
    "Shot from the driver's seat looking forward, photorealistic, cinematic, 16:9, dramatic lighting. "
    "No other text or logos beyond those specified. "
)

# (name, optional layout, vehicle context)
SCENES = [
    # ========== DEALERS & TUNERS ==========
    ("persona-dealer-shop", None,
     "Interior of a high-end tuning shop service bay at night, polished concrete floor, professional LED overhead lighting. "
     "A gleaming pro-touring muscle car on a lift in the background, soft bokeh. In the foreground, the dash sits on a clean diagnostic bench "
     "beside a laptop and a CAN bus analyzer, operating — the screen showing a clean modern layout with RPM arc and temps. "
     "Cinematic, commercial aesthetic. No steering wheel — this is a dealer product shot."),

    ("persona-dealer-install", "race-data",
     "Interior of a race shop during a dashboard install — a technician's gloved hands reaching in from the side, "
     "routing a harness behind the dash in the cockpit of a Porsche 911 GT3 cup car. Roll cage visible. "
     "Sparse professional garage background in bokeh. The dash is lit up with the race-data layout showing sector times. "
     "Driver's seat POV. Cinematic installation photography, warm rim light."),

    ("persona-dealer-showroom", None,
     "A sleek tuning shop showroom display — three Power Gauge Pro dashes mounted on carbon-fiber stands at different heights, "
     "each showing a different on-screen layout (modern track, classic analog, overland). Dark backdrop, dramatic orange accent lighting, "
     "polished black floor reflection. Cinematic product showcase. No vehicles, no steering wheel. 16:9."),

    # ========== RESTOMODS ==========
    ("persona-resto-nova", None,
     "Interior of a '69 Chevy II Nova SS restomod at night in a warehouse. Vintage houndstooth bucket seats, "
     "a chrome three-spoke steering wheel with a retro wood rim in the foreground. Black leather dash, chrome trim. "
     "The PGP dash is mounted in the original cluster cavity, displaying a skeuomorphic layout with twin round gauges "
     "(speedo + tach) in chrome bezels over a dark background. Warm tungsten ambient light, moody garage atmosphere."),

    ("persona-resto-bronco", None,
     "Interior of a '72 Ford Bronco restomod on a rocky Moab trail at dawn. Olive-green painted dash, chunky metal dash knobs, "
     "a black and white 3-spoke steering wheel in the foreground. Roll cage bars visible in the cabin. "
     "The PGP dash is installed in the original binnacle location displaying an overland layout with compass heading "
     "'NW 315°', elevation 6400 FT, outside temp 52°F, and a simple speedometer. Red rocks visible through the windshield."),

    ("persona-resto-c10", None,
     "Interior of a 1972 Chevy C10 longbed pickup restomod. Bench seat, column-shift automatic, a slim two-spoke "
     "steering wheel in the foreground, metal dash with blue vinyl trim. Warm golden-hour light streaming through the windshield onto "
     "a desert blacktop ahead. The PGP dash is flush-mounted into the cluster opening displaying a clean analog-style speedometer "
     "layout with cream-and-red classic gauge styling. Vintage American truck aesthetic."),

    # ========== RACERS ==========
    ("persona-racer-formula", "race-data",
     "The snug carbon-fiber cockpit of a Formula 4 / F1600 open-wheel car mid-stint. A small round Alcantara racing "
     "steering wheel with a central shift-light strip in the very foreground, the driver's gloved hands gripping it. "
     "Black carbon tub on all sides, HANS-compatible seat. The PGP dash is mounted on the steering column behind the wheel "
     "displaying the race-data layout faithfully — gear indicator '3', brake/throttle arcs, sector times, running lap time. "
     "Motion-blurred curbs visible past the driver's visor. Cinematic motorsport."),

    ("persona-racer-gt3", "race-data",
     "The cockpit of a Porsche 992 GT3 cup car mid-corner on a road course at golden hour. An Alcantara flat-bottom "
     "rectangular race wheel in the foreground. Full roll cage visible, HANS-compatible bucket. The PGP dash mounted on the "
     "steering column displays the race-data layout with gear '4', brake/throttle traces, sector times, and fastest lap. "
     "Motion-blurred apex curbs and another GT3 visible behind through the side window. Dramatic motorsport photography."),

    ("persona-racer-drag", None,
     "The cockpit of a Pro Mod drag car at the starting line. A small rectangular butterfly steering wheel in the foreground, "
     "driver's Nomex-gloved hands on the wheel. Full cage, parachute handles visible. The PGP dash mounted across the top of "
     "the dash displays a drag-strip layout — BIG 'STAGED' text at top, green amber-amber-amber christmas tree indicators on the left, "
     "60-FT and 1/4-MILE timers on the right, MPH readout in huge white numerals. Through the windshield: a lit drag strip at night."),

    # ========== OFFROAD & BAJA ==========
    ("persona-offroad-crawler", None,
     "The cockpit of a heavily-built Jeep JK rock crawler mid-climb up a rocky obstacle. A skinny black suede wheel in the foreground, "
     "roll cage tubing, grab handles, driver's gloved hands white-knuckled. The PGP dash mounted in the factory cluster location "
     "shows a crawler layout with large pitch angle indicator (+18°), roll angle (+4°), tire pressures on all four corners, "
     "and a transfer-case mode indicator showing '4-LO'. Red sandstone visible through the windshield."),

    ("persona-offroad-shortcourse", "race-data",
     "The cockpit of a Pro-4 Trophy Short-Course truck mid-race at Crandon International Raceway. An Alcantara racing wheel in foreground, "
     "driver's Nomex gloves visible, full cage, racing bucket, harness straps. Through the windshield: huge mid-air over a jump, "
     "another truck ahead, dirt berms. The PGP dash mounted on a cage-bar display plate shows the race-data layout with sector times "
     "and gear '3'. Cinematic action photography."),

    ("persona-offroad-dune", None,
     "The cockpit of a desert-prepped Ford Raptor cresting a massive sand dune at golden hour. Factory Raptor steering wheel with "
     "orange contrast stitching in the foreground. Through the windshield: an endless orange dune sea, dust trailing from another rig ahead. "
     "The PGP dash is installed in the factory cluster location displaying an offroad layout with pitch and roll indicators, "
     "tire pressure for each wheel, and a large compass heading with GPS coordinates."),

    # ========== SXS / POWERSPORTS ==========
    ("persona-sxs-canam", "military-real",
     "The cockpit of a Can-Am Maverick X3 Turbo RR mid-air over a desert whoops section at golden hour. A Can-Am 4-spoke suede wheel "
     "with red 12 o'clock stripe in the foreground, driver's gloved hands on the wheel, roll cage visible overhead. "
     "Through the cage: dust kicking up mid-jump, desert terrain. The PGP dash is mounted in the dash-pod location and displays the "
     "military-real layout (digital camo background, PRNDL, hex-framed gauges, yellow needles). Full action shot."),

    ("persona-sxs-rzr", None,
     "The cockpit of a Polaris RZR Pro R Ultimate on a dusk Baja trail. Aftermarket 3-spoke suede wheel in foreground, full cage, "
     "harnesses, gloved hands. The PGP dash mounted across the cage bar shows a custom SxS layout with large MPH '48', "
     "RPM arc at 7200, engine temp, intercooler temp, and a suspension-travel graph at the bottom. Through the cage: a dusk prairie "
     "and another RZR tailing in a dust cloud. Cinematic."),

    ("persona-sxs-dunes", None,
     "The cockpit of a Can-Am X3 at the top of Glamis dunes at golden hour. A suede racing wheel in foreground, "
     "passenger seat with a co-driver's hand-grip visible. Through the cage: endless orange sand, a crowd of dune rigs below. "
     "The PGP dash mounted in the cluster pod shows a clean offroad layout with large speed, a sand-dune-shaped icon, "
     "gear selector, fuel gauge, and a cage of warning indicators. Dust haze, long shadows."),

    # ========== OVERLAND ==========
    ("persona-overland-jeep", None,
     "The cockpit of a Jeep Wrangler Rubicon overland build at a lakeside campsite at dawn. A factory Jeep steering wheel in foreground, "
     "roll cage pad visible. Through the windshield: still alpine lake at sunrise, pine trees, a rooftop tent partially visible. "
     "The PGP dash is mounted in the factory cluster location showing a trail layout with heading 'N 012°', elevation 8,450 FT, "
     "outside temp 38°F, tire pressures, and a simple speedometer. Warm magic-hour light."),

    ("persona-overland-river", None,
     "The cockpit of a Toyota Land Cruiser 80-series mid-water-crossing in a rocky Icelandic river at dawn. A Land Cruiser 4-spoke wheel "
     "in foreground. Through the windshield: water at hood-height splashing up, rocky mountain river, fog, moody cold light. "
     "The PGP dash in the factory cluster shows an overland water-crossing layout with pitch/roll angle gauges, water-depth warning, "
     "elevation, and a compass. Cinematic expedition photography, cold blue tones."),

    ("persona-overland-rooftop", None,
     "The cockpit of a modified Toyota Tacoma overland rig at dusk parked at a high-altitude overlook. "
     "Factory Tacoma wheel in foreground, TRD badge. Through the windshield: vast mountain range at dusk, alpenglow on peaks, "
     "stars starting to appear. The PGP dash mounted in the factory cluster shows an overland layout with heading, "
     "elevation '12,209 FT', exterior temp '14°F', battery voltage, and a topographic-map background. Moody, cinematic."),

    # ========== COMMERCIAL / FLEET ==========
    ("persona-fleet-firetruck", None,
     "The cockpit of a modern American fire engine (pumper). A massive black three-spoke commercial steering wheel with "
     "chrome horn button in foreground. Utility switches and radio on the dash, commercial vehicle interior, dash-mounted "
     "siren controls. The PGP dash is mounted in the center console displaying a commercial vehicle layout — big speed readout, "
     "air pressure gauge, water tank level, engine hours, DEF level, and PTO status. Through the windshield: a city street, "
     "emergency lights reflecting on nearby buildings at night."),

    ("persona-fleet-semi", None,
     "The cockpit of a Peterbilt 389 long-hood semi truck at dawn on an open western highway. A classic chrome-spoked large-diameter "
     "truck steering wheel in foreground. Retro analog-style center console visible. The PGP dash mounted in the cluster location "
     "shows a J1939 heavy-duty layout with MPH, RPM, engine temp, oil pressure, fuel rate, DEF level, and engine hours '28,436'. "
     "Through the windshield: a vast desert highway, distant mountains, golden sunrise light."),

    ("persona-fleet-tractor", None,
     "The cab of a modern John Deere 8R farm tractor mid-field at golden hour. A small orange tractor steering wheel in foreground, "
     "hydraulic control joysticks visible on the armrest. Through the front glass: a wheat field being cut, dust swirling, "
     "golden light. The PGP dash mounted on the A-pillar console shows a farm-equipment layout with engine hours, fuel rate, "
     "PTO rpm, hydraulic pressure, GPS guidance line, and field-work completion percentage. Cinematic agricultural photography."),

    # ========== KIT CARS ==========
    ("persona-kit-cobra", None,
     "The snug cockpit of a Shelby Cobra 427 replica (Factory Five style) at a cars-and-coffee meet. A large-diameter wood-rim "
     "banjo-spoke Moto-Lita steering wheel in foreground, classic black Stewart-Warner gauges visible but the center cluster "
     "has the PGP dash mounted displaying a Smiths-inspired vintage gauge layout with cream faces, black numerals, and red needles. "
     "Leather bucket seat, chrome windshield pillar, side-pipes reflected in the hood. Warm morning light, other cars in bokeh."),

    ("persona-kit-gt40", None,
     "The tiny low cockpit of a Superformance GT40 MkII replica in a race paddock at dawn. A small Alcantara race wheel "
     "with red 12 o'clock stripe in the foreground — the driver is nearly lying down in the seat. Through the low windshield: "
     "misty paddock, sister GT40s, Ford Motor Company tent. The PGP dash is mounted in the factory location displaying a "
     "Le Mans–style layout with large central speedometer, tachometer arc with blue gauge, and race warning lights. "
     "Gulf-livery blue-and-orange tones reflected in the interior. Cinematic."),

    ("persona-kit-seven", None,
     "The minimalist cockpit of a Caterham Seven on a twisty British B-road. A tiny wood-rim momo steering wheel right in the "
     "driver's chest, gloved hands on it. Through the tiny windshield: a hedgerow-lined country lane, green hills, misty morning. "
     "The PGP dash is mounted in a custom-machined aluminum pod, filling the view — displaying a minimalist layout: "
     "big central '3' gear, MPH '74', shift-light strip across the top, no extra fluff. Alcantara and aluminum interior."),

    # ========== MARINE ==========
    ("persona-marine-center", "modern-gradient",
     "The helm of a 38-foot offshore center-console performance boat ('Mystic' or 'Midnight Express' style) on open water at golden hour. "
     "A stainless steel and black-leather sport steering wheel in foreground, a five-gang throttle cluster to the right. "
     "Through the windshield: open gulf water, whitecaps, a distant island. The PGP dash is mounted in the helm dash pod "
     "displaying the modern-gradient layout faithfully (blue-red concentric MPH arcs, CRUISE 88, fuel/oil/coolant bars). "
     "Teak deck, stainless hardware visible. Cinematic marine photography."),

    ("persona-marine-sportfish", None,
     "The helm of a 52-foot sportfishing convertible (Viking, Hatteras style) mid-offshore at dawn with outrigger rods visible. "
     "A classic destroyer-style stainless steel wheel in foreground. Through the windshield: calm Atlantic water, purple dawn sky, "
     "tuna-tower shadow on the water ahead. The PGP dash in the helm displays a marine layout with depth '280 FT', "
     "sea surface temp '74°F', engine hours, twin fuel gauges, GPS coordinates, and radar overlay. Luxury marine aesthetic."),

    ("persona-marine-race", None,
     "The cockpit of a Super Boat International race catamaran mid-throttle in open water, spray flying. A tiny padded F1-style "
     "steering wheel in foreground, racing harness over the driver's shoulders, throttleman's hand visible to the right. "
     "Through the small windshield: huge spray, blue offshore water, another race cat ahead at full speed. "
     "The PGP dash mounted on the dash pod shows a race-marine layout with huge MPH, engine RPM twin arcs for both motors, "
     "throttle positions, and lap timer. Harsh midday sun, cinematic offshore racing."),
]

def gen(name, layout, vehicle):
    out = OUT / f"{name}.png"
    if out.exists() and out.stat().st_size > 10_000:
        print(f"skip {name}"); return
    parts = [{"inlineData": {"mimeType": "image/jpeg", "data": DASH_REF_B64}}]
    if layout:
        parts.append({"inlineData": {"mimeType": "image/jpeg", "data": layout_b64(layout)}})
    prompt = BASE + "\nVEHICLE CONTEXT: " + vehicle
    parts.append({"text": prompt})
    body = json.dumps({
        "contents": [{"parts": parts}],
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
                    print(f"ok {name} {out.stat().st_size}B"); return
            print(f"no image for {name}: {json.dumps(data)[:300]}"); return
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}"); time.sleep(4)
    print(f"FAILED {name}")

if __name__ == "__main__":
    want = sys.argv[1:]
    for name, layout, v in SCENES:
        if want and name not in want: continue
        gen(name, layout, v)
