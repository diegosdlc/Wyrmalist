# Deki counter smoke test

## Why
Validate the tablet → GitHub → Deki → browser/ESP32 workflow before building game mechanics.

## What changes
- A single C++ counter component, a Deki scene with a readout and a button.
- Repeatable headless project generation and WebAssembly build.
- Native ESP32 build path using the same project and component.
- GitHub Actions validation and web deployment after merge.

## Impact
No gameplay or GDD changes. The exact Waveshare board is not yet specified.
