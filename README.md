# Voltball ZMK Config

Voltball is an AA-powered 3x5 split ZMK keyboard using nice!nano v2 controllers. The right half includes a PAW3222 trackball.

![Voltball keymap](keymap-drawer/voltball.svg)

Current assumptions:

- Split layout with 44 keys total
- Logical matrix is `4x12`
- Each half scans `4x6`
- Right half includes a PAW3222 trackball
- Battery is `AA` and uses `zmk-feature-non-lipo-battery-management`

Files of interest:

- `build.yaml`: build targets for `voltball_left` and `voltball_right`
- `boards/shields/voltball`: shield definition
- `config/voltball.keymap`: keymap with base, number, symbol, function, and Bluetooth layers
- `config/voltball.json`: keymap-drawer layout metadata
- `keymap_drawer.config.yaml`: keymap-drawer rendering config

Battery notes:

- Default ZMK `vbatt` is disabled in favor of `zmk,non-lipo-battery`
- `config/west.yml` includes `zmk-feature-non-lipo-battery-management`

## DYA Studio

GitHub Actions builds `voltball_left.uf2`, `voltball_right.uf2` and `settings_reset.uf2` and bundles them in the `firmware` artifact. Flash the matching left and right images and connect the right half over USB to DYA Studio. Studio locking is disabled. The left half relays settings and matrix diagnostics over the split link.

The Trackball page exposes PAW3222 resolution (default 950 CPI, hardware steps of 38) and force-awake. Layer 1 sends arrow keys. Layer 5 scrolls with inverted Y and 1/10 scaling. Normal pointer movement temporarily activates layer 3 for 500 ms at a threshold of 100.
