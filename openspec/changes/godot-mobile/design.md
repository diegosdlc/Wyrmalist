## Architecture
Godot 4.5.1 stable (pinned editor and matching export templates), GDScript, Compatibility renderer, single-threaded Web exports. The project lives in game/ and can be opened in the Android Godot editor. Use responsive Control scenes and native touch input; portrait mobile is the initial layout, with adaptive tablet and browser sizing.

The counter model is independent from the UI; a headless integration test instantiates the main scene and activates the real button. Future gameplay modules and assets remain in the same project. GPS is outside the core loop; a provider boundary will be introduced when location is actually required. The synthetic map is a future optional point-and-click scene, not a dependency of the smoke test.

CI builds Web and Android independently. Pages consumes verified Godot web artifacts from trusted same-repository runs, retaining the last successful version per branch. iOS export is prepared separately; macOS/Xcode, Apple development team and signing are required for device distribution. No release credentials enter Git.
