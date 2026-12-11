## ADDED Requirements

### Requirement: Shared Godot game
The game SHALL use a single Godot project and GDScript for Web, Android and iOS targets.

#### Scenario: Counter smoke test
- **WHEN** the player opens the game
- **THEN** the count starts at zero
- **AND** each completed button activation increases it by exactly one

#### Scenario: Touch and screen size
- **WHEN** the game is opened on a phone, tablet or browser
- **THEN** the controls remain visible and usable without a circular hardware mask

### Requirement: Location-independent gameplay
The game SHALL start and support its core gameplay without real-world location, GPS hardware, companion devices or location permissions.

#### Scenario: Location unavailable
- **WHEN** location services are unavailable or denied
- **THEN** startup and the counter remain functional

### Requirement: Tablet-first delivery
CI SHALL execute headless tests and produce a single-threaded Web export and an Android debug APK, with independent jobs.

#### Scenario: Branch preview
- **WHEN** a trusted branch produces a successful Web export
- **THEN** Pages publishes it below /preview/<branch>/
- **AND** open same-repository PRs have a /preview/pr-<number>/ alias
- **AND** main remains the stable root

#### Scenario: Native platform failure
- **WHEN** Android export fails but Web export succeeds
- **THEN** the web preview is still eligible for publication

#### Scenario: iOS export
- **WHEN** a macOS runner and a valid Apple development team are configured
- **THEN** the project can be exported to an Xcode project without duplicating gameplay code
