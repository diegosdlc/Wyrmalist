## Why
The dedicated ESP32 device no longer justifies its scope and integration cost. Wyrmalist moves to Android and iOS, retaining browser previews for tablet-first development.

## What Changes
- Replace the unmerged Deki/ESP32 experiment with a native Godot 4 project and GDScript.
- Port the counter smoke test to a responsive touch-friendly scene.
- Build and test using headless Godot; export Web and Android debug APK artifacts.
- Prepare an iOS export preset; signed distribution requires Apple credentials.
- Keep Pages previews per branch and PR.
- Do not require GPS, phone pairing, a real-world map, or location permissions for gameplay. A synthetic point-and-click map can be added independently later.

## Impact
The existing Deki branch is historical, not a supported target. Gameplay design documents and toolkit templates are retained. No new gameplay is introduced by this migration.
