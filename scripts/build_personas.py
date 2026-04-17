#!/usr/bin/env python3
"""Generate persona landing pages from a shared template."""
import pathlib, textwrap

ROOT = pathlib.Path(__file__).parent.parent

def page(slug, title, meta, eyebrow, h1_plain, h1_accent, lead,
         hero_bg, pillars, showcase_imgs, layout_highlight, cta_head):
    p = pillars
    tiles = "\n    ".join(
        f'<div class="tile"><img src="{src}" alt=""/><div class="tag"><span class="dash"></span>{tag}</div></div>'
        for src, tag in showcase_imgs
    )
    pillars_html = "\n      ".join(
        f'<div class="feat"><div class="feat__num">{n}</div><h3>{h}</h3><p>{body}</p></div>'
        for n, h, body in p
    )
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{title}</title>
<meta name="description" content="{meta}"/>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="/css/main.css"/>
<link rel="icon" type="image/png" href="/assets/img/logo.png"/>
</head><body>
<nav class="nav"><a href="/"><img class="nav__logo" src="/assets/img/logo.png" alt="PGP"/></a>
<div class="nav__links"><a href="/">Home</a><a href="/digital-dash.html">Digital Dash</a><a href="/customization.html">Customize</a><a href="/compatibility.html">Compatibility</a><a href="/durability.html">Durability</a><a href="/for/" class="active">For</a><a href="/gallery.html">Gallery</a><a href="/contact.html">Contact</a></div>
<a href="/contact.html" class="nav__cta">Reserve →</a>
<button class="nav__burger" aria-label="Menu"><span></span><span></span><span></span></button></nav>

<section class="page-hero">
  <div class="page-hero__bg" style="background-image:url('{hero_bg}')"></div>
  <div class="scroll-ring"></div>
  <div class="container">
    <div class="crumbs"><a href="/">PGP</a><span class="sep">/</span><a href="/for/">For</a><span class="sep">/</span><span>{eyebrow}</span></div>
    <div class="eyebrow" style="margin-bottom:24px">{eyebrow}</div>
    <h1 class="display-xl">{h1_plain} <span class="accent glow-text">{h1_accent}</span></h1>
    <p class="lead" style="margin-top:32px; max-width:62ch">{lead}</p>
  </div>
</section>

<section class="features">
  <div class="container">
    <div class="section-head reveal">
      <div><div class="eyebrow" style="margin-bottom:18px">Why PGP</div><h2 class="display-lg">Built for <span class="accent">{eyebrow.lower()}.</span></h2></div>
      <p class="right muted">Three reasons this is the dash your build has been waiting for.</p>
    </div>
    <div class="feature-grid reveal">
      {pillars_html}
    </div>
  </div>
</section>

<section style="background:var(--bg); padding-top:40px">
  <div class="container">
    <div class="section-head reveal">
      <div><div class="eyebrow" style="margin-bottom:18px">Layouts &amp; Renders</div><h2 class="display-lg">{layout_highlight[0]}</h2></div>
      <p class="right muted">{layout_highlight[1]}</p>
    </div>
  </div>
  <div class="gallery-grid reveal">
    {tiles}
  </div>
</section>

<section class="cta-band"><div class="container cta-band__inner"><h2>{cta_head}</h2>
<a class="btn" href="/contact.html">Talk to us <svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div></section>

<footer><div class="container"><div class="foot-grid">
<div class="foot-col"><img class="logo-mark" src="/assets/img/logo.png" alt="PGP"/><p class="muted" style="font-size:14px;max-width:34ch">Race-grade digital dashboards, designed in Michigan.</p></div>
<div class="foot-col"><h4>Product</h4><a href="/digital-dash.html">Digital Dash</a><a href="/customization.html">Customization</a><a href="/compatibility.html">Compatibility</a><a href="/durability.html">Durability</a></div>
<div class="foot-col"><h4>For</h4><a href="/for/dealers.html">Dealers &amp; Tuners</a><a href="/for/restomods.html">Restomods</a><a href="/for/racers.html">Racers</a><a href="/for/offroad.html">Offroad</a><a href="/for/overland.html">Overland</a><a href="/for/fleet.html">Commercial</a><a href="/for/marine.html">Marine</a></div>
<div class="foot-col"><h4>Follow</h4><a href="https://facebook.com/powergaugepro" target="_blank">Facebook</a><a href="https://instagram.com/powergaugepro" target="_blank">Instagram</a></div>
</div><div class="foot-bottom"><div>© <span data-year></span> Power Gauge Pro LLC</div><div>Made in USA</div></div></div></footer>
<script src="/js/main.js" defer></script>
</body></html>
"""

PAGES = {
  "dealers.html": dict(
    title="For Dealers & Tuners · Power Gauge Pro",
    meta="Bulk pricing, shop accounts, lock-based team editing, and cloud-managed customer builds for shops and tuners.",
    eyebrow="Dealers & Tuners",
    h1_plain="Turn PGP into",
    h1_accent="your upsell.",
    lead="A shop account, a managed fleet of customer builds, bulk pricing, and a layout marketplace where your work pays you every time it sells. PGP is the dash you'll end up recommending anyway — make it part of the build sheet.",
    hero_bg="/assets/generated/hero-customize.png",
    pillars=[
      ("01 / BULK PRICING", "Volume tiers.", "Tiered wholesale pricing unlocks at 5, 10, and 25 units. Dedicated account manager included at the top tier."),
      ("02 / SHOP ACCOUNTS", "Fleet-style management.", "Manage dozens of customer builds from one account. Lock-based editing keeps your techs out of each other's way."),
      ("03 / MARKETPLACE REVENUE", "Get paid for your taste.", "Publish layouts to the marketplace. Every sale earns you revenue — analytics and payouts are baked in."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-resto-chrome.png", "Restomod"),
      ("/assets/generated/veh-supercar-night.png", "Exotic"),
      ("/assets/generated/veh-overland-dual.png", "Overland"),
      ("/assets/generated/veh-baja-trophy.png", "Race"),
      ("/assets/generated/dash-track.png", "Track"),
      ("/assets/generated/dash-muscle.png", "Pro Touring"),
    ],
    layout_highlight=("Every taste, <span class='outline'>covered.</span>",
                      "From restomod analog to supercar gradient, one shop can deliver any look a customer wants."),
    cta_head="Become a dealer.",
  ),

  "restomods.html": dict(
    title="For Restomods · Power Gauge Pro",
    meta="Modern internals, factory-look bezels, skeuomorphic analog layouts. The OEM gauge cluster your classic wishes it had.",
    eyebrow="Restomods",
    h1_plain="Period-correct face.",
    h1_accent="Modern guts.",
    lead="Drop PGP into a '68 Camaro, a '55 Chevy, a '72 Bronco, a '71 Scout — and render a gauge cluster that looks like it came from the factory. Or don't. Skeuomorphic chrome-and-carbon one day, modern bar-graph race the next. One dash, infinite faces.",
    hero_bg="/assets/generated/hero-bg.png",
    pillars=[
      ("01 / BEZELS", "Factory fit, factory finish.", "Certified bezel partners for F-body, Mustang, Corvette, muscle pickups, classic Jeeps. Applications added monthly."),
      ("02 / ANALOG FACES", "Round gauges. Chrome rings. Real needles.", "Skeuomorphic layouts that read like OEM — but behind the glass, a 1000-nit multi-core dash, not a painted face."),
      ("03 / MODERN TOUCH", "Nav. Music. Lap times.", "Swap instantly from 'Hemi Cuda factory-look' to a modern track layout with live telemetry. One soft button, zero compromises."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-resto-chrome.png", "'68 Camaro"),
      ("/assets/generated/dash-muscle.png", "Pro Touring"),
      ("/assets/img/ref-layout.jpg", "Carbon Classic"),
      ("/assets/img/beach-classic.png", "Coastal Cruiser"),
      ("/assets/img/drone-rod.png", "Hemi Cuda"),
      ("/assets/generated/dash-mountain-road.png" if (ROOT/'assets/generated/dash-mountain-road.png').exists() else "/assets/generated/mountain-road.png", "Mountain"),
    ],
    layout_highlight=("Looks OEM. <span class='outline'>Reads modern.</span>",
                      "Faithful to the era your car was built in. Powered by the decade you're driving it in."),
    cta_head="Build a classic that drives like a new car.",
  ),

  "racers.html": dict(
    title="For Racers · Power Gauge Pro",
    meta="Circuit, drag, rally, time attack — predictive shift lights, lap timing, split delta, pace notes, 60-ft timers, datalog playback.",
    eyebrow="Racers",
    h1_plain="Seconds come from",
    h1_accent="data.",
    lead="Circuit, drag, rally, time attack, autocross — PGP speaks every dialect of motorsport. Predictive shift lights. Split delta. Pace notes with stage-time tracking. Christmas-tree 60-ft + 1/4-mile. And a datalog you'll actually review after the session.",
    hero_bg="/assets/generated/hero-bg.png",
    pillars=[
      ("01 / CIRCUIT", "Tach arc. Shift light. Split delta.", "Predictive shift from your actual lap telemetry. Sector splits. Last lap, best lap, and a live delta bar that tells you if you're on pace."),
      ("02 / DRAG", "Big MPH. 60-ft. 1/4 mile.", "Christmas-tree aware staging. 60-ft, 330, 660, 1000, 1/4 mile, trap speed. Predictive launch indicator that flags a red light before you cut it."),
      ("03 / RALLY", "Pace notes. Stage time. Mud.", "Pace-note display synced to GPS. Split deltas. Time cards. And an IP65 chassis that eats rain stages for breakfast."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-baja-trophy.png", "Trophy Truck"),
      ("/assets/generated/dash-track.png", "Circuit"),
      ("/assets/generated/dash-drag.png", "Drag"),
      ("/assets/generated/dash-rally-wet.png", "Rally"),
      ("/assets/img/layouts/race-data.jpg", "Race Data"),
      ("/assets/generated/dash-mud-on.png", "Mud"),
    ],
    layout_highlight=("Every series. <span class='outline'>Every format.</span>",
                      "Swap layouts by trigger — RPM redline, GPS geofence at the track, reverse gear in the paddock."),
    cta_head="Shave seconds. Log data. Go fast.",
  ),

  "offroad.html": dict(
    title="For Offroad & Baja · Power Gauge Pro",
    meta="Trophy trucks, prerunners, rock crawlers, short-course — IP65 sealed, G-force tolerant, trail cams, pitch/roll, tire temps.",
    eyebrow="Offroad",
    h1_plain="Eats dust.",
    h1_accent="Logs everything.",
    lead="Trophy trucks, prerunners, rock crawlers, short-course — PGP was engineered to take the hit. IP65 against dust and water. AEC-Q100 Grade 3 silicon against the heat. Trail cams, pitch/roll, tire temps, diff temps, compass heading, suspension travel.",
    hero_bg="/assets/generated/hero-contact.png",
    pillars=[
      ("01 / SEALED", "IP65. Vibration-tested.", "Dust-tight, water-resistant, and certified for the vibration profile of a commercial vehicle dash. Take the whoops without a thought."),
      ("02 / TELEMETRY", "Everything that matters.", "Pitch. Roll. Heading. Tire temps. Diff temps. Shock travel. AFR. Coolant. GPS speed. All overlaid on a trail map or a camera feed."),
      ("03 / TRAIL CAMS", "Front. Rear. Rock crawl.", "Composite video input — wire up as many cams as you can stand and trigger them on reverse, on a button, or on a speed threshold."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-baja-trophy.png", "Trophy Truck"),
      ("/assets/generated/dash-offroad-sand.png", "Prerunner"),
      ("/assets/generated/dash-sand-on.png", "Sand"),
      ("/assets/generated/dash-mud-on.png", "Mud"),
      ("/assets/generated/dash-dust-on.png", "Dust"),
      ("/assets/generated/veh-sxs-desert.png", "SxS"),
    ],
    layout_highlight=("Mud on the glass. <span class='outline'>Data still flowing.</span>",
                      "Sealed to the standard that matters. Readable in the sun. Dimmable at night."),
    cta_head="Built for the whoops.",
  ),

  "sxs.html": dict(
    title="For SxS & UTVs · Power Gauge Pro",
    meta="Drop-in digital cluster for Can-Am X3, RZR Pro R, Maverick, Talon — CTIS, diff temp, launch ctrl, suspension telemetry.",
    eyebrow="Powersports",
    h1_plain="For the side-by-side",
    h1_accent="that deserves better.",
    lead="Can-Am X3. RZR Pro R. Maverick X3. Talon. Yamaha YXZ. The OEM cluster is a compromise — PGP isn't. Drop in a 10.25&quot; or 12.3&quot;, run a second 10.25&quot; on the passenger side, and put everything you care about on the glass.",
    hero_bg="/assets/generated/hero-contact.png",
    pillars=[
      ("01 / DROP-IN FIT", "Partner bezels for the majors.", "Application-specific bezels for Can-Am, RZR, Maverick, Talon, and YXZ. Wire harness pre-pinned for the OEM connector."),
      ("02 / TOUCH + OUTPUT", "Light bars, winches, lockers.", "Drive switched outputs right from the dash. Wire an accessory, tap a button, watch it light up. No rocker-switch panels needed."),
      ("03 / DUAL SCREEN", "Driver cluster + passenger console.", "Run a second PGP on the passenger side. Different layout. Pass off nav. Monitor shock temps. Cat video if you're into that."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-sxs-desert.png", "Can-Am X3"),
      ("/assets/generated/dash-offroad-sand.png", "Desert"),
      ("/assets/img/layouts/military-real.jpg", "Military"),
      ("/assets/generated/dash-sand-on.png", "Dust"),
      ("/assets/generated/dash-dust-on.png", "Dust"),
      ("/assets/generated/dash-mud-on.png", "Mud"),
    ],
    layout_highlight=("Purpose-built for <span class='outline'>the cage.</span>",
                      "Cluster, passenger screen, and custom layouts — the SxS upgrade path you actually wanted."),
    cta_head="Upgrade your cage.",
  ),

  "overland.html": dict(
    title="For Overland & Expedition · Power Gauge Pro",
    meta="Dual-screen installs for overland rigs — driving data on the cluster, tire pressure, 4WD mode, and HVAC on the console.",
    eyebrow="Overland",
    h1_plain="Two screens.",
    h1_accent="One adventure.",
    lead="Overland rigs deserve more than a dumb infotainment. Run PGP as a dual-screen install — the instrument cluster behind the wheel, the center console on the dash. Driving data on one. CTIS, 4WD mode, diff locks, HVAC, trip computer on the other.",
    hero_bg="/assets/generated/hero-customize.png",
    pillars=[
      ("01 / DUAL SCREEN", "Cluster + console.", "Two 12.3&quot; PGPs, wired to the same CAN network, syncing the same telemetry, showing two completely different layouts. Drop 'em both in."),
      ("02 / CTIS + 4WD", "Tire pressure on tap.", "Route CAN signals to a tire-pressure control layout. Lift, lower, pre-trail, highway presets. Four-wheel steering modes. Diff locks with visual confirmation."),
      ("03 / MAPS + TRAIL", "Compass. Elevation. Camera.", "Heading. Altitude. Pitch/roll. External temp. Cabin temp. Trail-cam input. Track-map overlay. The cockpit of an expedition vehicle — finally."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-overland-dual.png", "Dual Screen"),
      ("/assets/generated/dash-snow.png", "Snow Pass"),
      ("/assets/img/layouts/hummer-console-5.jpg", "CTIS Layout"),
      ("/assets/img/layouts/hummer-console-2.jpg", "4WD Steering"),
      ("/assets/img/layouts/hummer-console-4.jpg", "HVAC"),
      ("/assets/generated/dash-snow-on.png", "Snow"),
    ],
    layout_highlight=("Every control, <span class='outline'>on screen.</span>",
                      "Run the full Hummer EV / modern SUV control suite on a second PGP dash. Factory-system quality without the factory."),
    cta_head="Two screens. One wire. Talk to us.",
  ),

  "fleet.html": dict(
    title="For Commercial & Fleet · Power Gauge Pro",
    meta="J1939 native. Fire trucks, refuse, service, agricultural, marine fleets — diagnostic-capable dashes built to automotive grade.",
    eyebrow="Commercial",
    h1_plain="Fire. Refuse.",
    h1_accent="Fleet. Farm.",
    lead="Full J1939 support means PGP drops into diesel pickups, Class-8 trucks, fire engines, refuse rigs, agricultural equipment, and commercial marine. One dash, any telemetry, proper diagnostics, and the ruggedness a municipal contract demands.",
    hero_bg="/assets/generated/hero-compat.png",
    pillars=[
      ("01 / J1939 NATIVE", "Heavy duty, out of the box.", "Engine hours, DEF level, fuel rate, EGR, transmission temp, hydraulics. Every SAE J1939 PGN is ready to map to a gauge, bar, or warning."),
      ("02 / DIAGNOSTICS", "Clear codes from the cab.", "Read and clear DTCs from the dash. Alias raw parameters to friendly names. Maintenance intervals driven by hours, not miles."),
      ("03 / FLEET MANAGEMENT", "One account, every rig.", "Shop accounts manage dozens of vehicles. Push firmware updates over WiFi. Log maintenance events and sync them to the cloud."),
    ],
    showcase_imgs=[
      ("/assets/generated/dash-offroad-sand.png", "Service Truck"),
      ("/assets/generated/dash-heat-on.png", "Desert Fleet"),
      ("/assets/generated/dash-muscle.png", "Classic Rescue"),
      ("/assets/generated/dash-snow.png", "Municipal"),
      ("/assets/img/layouts/military-real.jpg", "Rugged Layout"),
      ("/assets/img/dash-plugs.png", "Connectors"),
    ],
    layout_highlight=("One dash. <span class='outline'>Any chassis.</span>",
                      "From a Powerstroke service truck to a Mack refuse rig to a Cummins farm tractor."),
    cta_head="Spec a fleet. We'll quote it.",
  ),

  "kit-cars.html": dict(
    title="For Kit Cars & Replicas · Power Gauge Pro",
    meta="Cobra, GT40, Seven, Ariel Atom, Lotus replica — a dash cluster that fits where factory clusters won't, looks like anything you want.",
    eyebrow="Kit Cars",
    h1_plain="The cluster your",
    h1_accent="kit never had.",
    lead="Kit cars live between eras — a '65 Cobra body around a modern Coyote, a Seven running a Hayabusa, a GT40 replica with a stroker. Your gauge choice shouldn't be a compromise. Pick PGP, pick a layout — vintage Smiths-style, Le Mans, track-only — and swap in a tap.",
    hero_bg="/assets/generated/hero-bg.png",
    pillars=[
      ("01 / FITS ANYWHERE", "One cavity, every body.", "12.3&quot;, 10.25&quot;, or 7.25&quot; — three sizes, universal bracket mount, printable templates. Wedges into a Cobra dash or a GT40 binnacle without a shop visit."),
      ("02 / ENDLESS FACES", "Smiths to Stack to modern.", "Free layouts in the marketplace faithful to Smiths, Stack, and factory race gauges. Switch between era-correct and race-grade with a long press."),
      ("03 / ANY ECU", "Coyote, LS, K-series, Hayabusa.", "Native profiles for every standalone you'd put in a kit. CAN-open if you're running something exotic. IO expander if you're carbureted."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-supercar-night.png", "Exotic"),
      ("/assets/generated/dash-track.png", "Le Mans"),
      ("/assets/img/layouts/carbon-sport.jpg", "Carbon Sport"),
      ("/assets/img/ref-layout.jpg", "Carbon Classic"),
      ("/assets/img/layouts/basic-retro.jpg", "Retro"),
      ("/assets/generated/dash-muscle.png", "Muscle"),
    ],
    layout_highlight=("One dash. <span class='outline'>Every era.</span>",
                      "Cobra at the cars-and-coffee. Le Mans prototype on the track day. One tap between them."),
    cta_head="Finish the build.",
  ),

  "marine.html": dict(
    title="For Marine · Power Gauge Pro",
    meta="Center-console helm dash for performance and offshore boats — sunlight-readable 1000 nits, IP65 sealed, depth / fuel / GPS.",
    eyebrow="Marine",
    h1_plain="On the water.",
    h1_accent="On the glass.",
    lead="Performance boats, offshore centers, jet boats, poker runs — PGP is a direct upgrade over the clunky multi-function displays of a decade ago. 1000-nit sunlight-readable panel. IP65 against spray. GPS, fuel burn, depth, trim tabs, engine telemetry, and the speedometer face you actually want.",
    hero_bg="/assets/generated/hero-bg.png",
    pillars=[
      ("01 / SUNLIGHT READABLE", "1000 nits. Polarized sunglasses fine.", "Optically bonded, capacitive, and bright enough to read on open water at noon. Ambient sensor dims it for night cruising."),
      ("02 / MARINE TELEMETRY", "Speed, depth, fuel, RPM.", "NMEA 2000 bridge in development. Native CAN J1939 for big diesels. Analog inputs for trim position, tank levels, bilge."),
      ("03 / SEALED", "Spray. Salt. Sun.", "IP65-rated housing, sealed connectors, corrosion-resistant fasteners. The dash outlasts the hull warranty."),
    ],
    showcase_imgs=[
      ("/assets/generated/veh-boat-cockpit.png", "Helm"),
      ("/assets/img/layouts/modern-gradient.jpg", "Modern Gradient"),
      ("/assets/img/layouts/sporty-gradient.jpg", "Sport"),
      ("/assets/generated/dash-rain-on.png", "Spray"),
      ("/assets/generated/dash-hero-water.png", "Wet"),
      ("/assets/generated/dash-hero-sand.png", "Sun"),
    ],
    layout_highlight=("Designed for <span class='outline'>salt and sun.</span>",
                      "Bright enough for the open gulf. Sealed against the spray that ruins lesser dashes."),
    cta_head="Outfit a helm.",
  ),
}

for slug, cfg in PAGES.items():
    out = ROOT / "for" / slug
    out.write_text(page(slug=slug, **cfg))
    print(f"wrote {out.relative_to(ROOT)}")
