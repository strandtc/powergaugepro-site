# Power Gauge Pro — Marketing Site

Static marketing site for [Power Gauge Pro](https://powergaugepro.com) — a customizable, rugged, race-grade digital dashboard for motorsport, off-road, overland, commercial, marine, and kit-car builds.

## Pages

- **`/`** — Home
- **`/digital-dash.html`** — Product / hardware / mounting / install
- **`/customization.html`** — PGP Studio editor, Pro Mode, Overlay Pages, Formula Engine, touch controls, cloud & marketplace
- **`/compatibility.html`** — Standalone ECUs, OBD-II, J1939, IO expanders
- **`/durability.html`** — IP65, AEC-Q100, weather-on-dash gallery
- **`/gallery.html`** — Render gallery
- **`/features/media.html`** — CarPlay & Android Auto (Media Kit add-on)
- **`/features/analytics.html`** — Live telemetry & post-race analytics
- **`/features/fleet.html`** — Fleet management console
- **`/for/`** — Persona hub (Dealers, Restomods, Racers, Offroad, SxS, Overland, Commercial, Kit Cars, Marine, Designers)
- **`/contact.html`**

## Local dev

```sh
python3 -m http.server 8766
open http://localhost:8766/
```

## Image generation

Renders are produced with Google Gemini 2.5 "Nano Banana Pro" (`gemini-3-pro-image-preview`). Scripts live in `scripts/`.

```sh
export GEMINI_API_KEY=...      # your own key
python3 scripts/generate_images.py           # hero + environment beauty shots
python3 scripts/generate_dash_variants.py    # weather-on-dash + vehicle variants
python3 scripts/generate_dash_in_vehicle.py  # dash-in-vehicle with layouts on screen
python3 scripts/generate_persona_renders.py  # persona landing page renders
python3 scripts/generate_features.py         # CarPlay / Analytics / Fleet hero imagery
python3 scripts/generate_designer_renders.py # designer persona
```

## Stack

- Vanilla HTML / CSS / JavaScript — no build step
- Rajdhani + JetBrains Mono via Google Fonts
- Interactions: scroll-driven zoom, mouse tilt, scroll-reveal, gauge SVG sweep, live-telemetry mock cells
