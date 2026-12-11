# Design

Pin the editor to Deki 0.50.1, the documented release with Web support. Use its own starter project generator and scene tools rather than maintaining a second HTML UI. The generated Deki project is a build artifact; the component and the declarative scene generator are versioned. The UI uses Deki2D TextComponent, ShapeComponent and ButtonComponent plus DekiInput InputCollider. Deki's click callback increments a C++ unsigned counter and refreshes the text. No OS-specific calls in the game code.

Web: Deki's web platform / Emscripten. ESP32: select a Deki board package and native platform matching the actual device; a LilyGO T-Deck is a reference ESP32-S3 target only, not a Waveshare firmware. Physical validation remains pending. GitHub Pages serves the real Deki web output, not a separate implementation.

CI builds on pull requests, stores web output and the generated project for inspection, and deploys to Pages on main when enabled.
