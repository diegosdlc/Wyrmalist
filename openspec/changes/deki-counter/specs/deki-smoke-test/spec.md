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
