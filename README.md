# CART3R: VICE CITY

An original, mobile-first, top-down open-city driving game prototype built for Safari and other modern browsers.

## Features in this prototype
- Touch joystick for walking and steering
- Enter/exit a sports car
- Accelerate and reverse buttons
- Generated city blocks, streets, parks and waterfront
- Ambient traffic
- Minimap, cash HUD and delivery mission
- Responsive layout with iPhone safe-area support
- PWA manifest and service worker for add-to-home-screen / caching

## Run locally
Requires Python 3.9+.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install and start:
```bash
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` on the same computer.

## Make it playable on iPhone Safari
A localhost URL on your computer is not automatically reachable from an iPhone over cellular. To get a shareable link:
1. Deploy this folder to a Python-compatible host that supports Flask (for example, Render or Railway).
2. Set the build/install command to `pip install -r requirements.txt`.
3. Set the start command to `gunicorn app:app`.
4. Ensure the host provides HTTPS.
5. Open the deployed HTTPS URL in Safari on your iPhone 17 Pro Max.
6. In Safari, tap Share -> Add to Home Screen for an app-like launch.

You must create/deploy the hosting service under your own account. This ZIP does not itself create a public internet URL.

## iPhone notes
- The game uses touch controls; no keyboard is required.
- For best results, use current Safari and close unused heavy tabs/apps.
- The renderer caps device pixel ratio at 1.65 to reduce GPU and battery load.
- 60 FPS is a target, not a guarantee; actual performance depends on browser load, thermal state, power mode and OS scheduling.
- The service worker requires HTTPS (or localhost) and caches the app shell after the first successful visit.

## Controls
- Left virtual joystick: move on foot / steer while driving
- ENTER CAR: enter or exit when close to the red car
- DRIVE GAS: hold to accelerate
- BRAKE REV: hold to reverse
- SPRINT: hold to move faster on foot

## Project structure
```text
cart3r_vice_city/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── manifest.webmanifest
    └── sw.js
```

## Important scope
This is an original 2D top-down prototype, not GTA VI, not a Rockstar product, and not a full 3D AAA open-world game. It uses original code and simple geometric art assets.
