## ADDED Requirements

### Requirement: Shared counter
The Deki scene SHALL display an integer initialized to zero and one increment button. Each completed button activation SHALL increment the displayed number exactly once.

#### Scenario: Increment twice
- **WHEN** the player activates the button twice
- **THEN** the displayed count is 2

#### Scenario: Restart
- **WHEN** the scene is started again
- **THEN** the displayed count is 0

### Requirement: Portable build
The same C++ component and scene SHALL be used for browser and supported ESP32 builds.

#### Scenario: Web build
- **WHEN** CI builds the web target
- **THEN** it produces the Deki HTML, JS, WASM and packaged assets for deployment

#### Scenario: ESP32 target
- **WHEN** an appropriate board package and ESP-IDF toolchain are available
- **THEN** the scene builds without replacing the game component

### Requirement: Waveshare hardware target
The intended physical target SHALL be the Waveshare ESP32-S3-Touch-AMOLED-1.75 family (SKU 31261, 31262 and GPS-equipped 31264). The same gameplay code SHALL support all three variants. Hardware compatibility SHALL NOT be inferred from a LilyGO reference build.

#### Scenario: Common hardware
- **WHEN** a supported Waveshare variant starts the game
- **THEN** it displays the counter on the 466 × 466 round CO5300 AMOLED and accepts input from the CST9217 touch controller without requiring a GNSS module

#### Scenario: Optional location hardware
- **WHEN** the standard board has no LC76G module
- **THEN** the game starts normally and does not attempt to use unavailable positioning hardware

#### Scenario: Web preview
- **WHEN** the web preview is opened
- **THEN** it represents the 466 × 466 circular visible area and does not require physical sensors

For future geolocation gameplay, use a platform-independent location provider: onboard GNSS when available, phone-supplied location over BLE on either variant, and simulated location for development. Absence of a valid location must not block startup or non-geolocated gameplay.

Hardware reference: https://github.com/waveshareteam/ESP32-S3-Touch-AMOLED-1.75/blob/main/HARDWARE_REFERENCE.md

Implementation status: pending board-specific boot configuration, touch and power integration, web viewport adaptation, and native compilation and hardware validation. Deki 0.50.0 display package lists CO5300 QSPI support as not yet board-tested, and does not list CST9217 touch support.
