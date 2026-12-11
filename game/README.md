# Wyrmalist — Deki counter

This is an experimental Deki integration, not the finished game. The C++ source and scene generation script are the source of truth. No separate browser game is maintained.

## Build
Use Deki Editor 0.40.1 with the bundled compiler. From the repository root:

```sh
python3 scripts/create-deki-counter.py /path/to/DekiEditor /tmp/WyrmalistCounter
DekiEditor --install-toolchain emscripten --platform web /tmp/WyrmalistCounter
DekiEditor --build-firmware --platform web /tmp/WyrmalistCounter
```

Serve the generated `generated/build/web/build/bin/Release` directory over HTTP (not file://). The workflow uploads the web output as an artifact; main deploys it to GitHub Pages if configured for GitHub Actions.

For ESP32 install the appropriate Deki board package, inspect `--list-platforms`, install `esp-idf`, and build the selected platform with `--build-firmware --platform <id>`. Do not flash a different board's firmware to a Waveshare. Its display, touch, pins and flash layout require the exact board model. A supported ESP32-S3 reference target can be used as a compile check.

## Acceptance
Open the web build on Android. Initial count is 0; each tap adds exactly 1; refreshing resets to 0. Repeat on the selected ESP32. No claim of successful Deki build until CI confirms it.
