"""Check the resolved build, including shield defaults and linked feature sources."""
from pathlib import Path
import sys

build = Path(sys.argv[1])
shield = sys.argv[2]
config = set((build / 'zephyr/.config').read_text().splitlines())
dts = (build / 'zephyr/zephyr.dts').read_text()

if shield in ('voltball_left', 'voltball_right'):
    settings = Path(__file__).resolve().parents[1] / 'boards/shields/voltball' / f'{shield}.conf'
    required = {line for line in settings.read_text().splitlines() if line.endswith('=y')}
    required.update({'CONFIG_ZMK_NON_LIPO_BATTERY_MANAGEMENT=y', 'CONFIG_ZMK_STATUS_LED=y'})
    if shield == 'voltball_right':
        required.add('CONFIG_ZMK_PAW3222_CUSTOM_SETTINGS=y')
        for node in ('pixart,paw3222', 'zmk,input-processor-runtime', 'cormoran,zmk-behavior-runtime-tapdance'):
            if node not in dts:
                sys.exit(f'Missing device tree compatible: {node}')
        if not any(build.rglob('paw3222_settings.c.obj')):
            sys.exit('Missing PAW3222 custom settings object')
    elif 'CONFIG_ZMK_STUDIO=y' in config:
        sys.exit('Unexpected Studio server on the peripheral')
    missing = required - config
    if missing:
        sys.exit(f'{shield} missing configuration: {sorted(missing)}')

if not (build / 'zephyr/zmk.uf2').stat().st_size:
    sys.exit(f'{shield} produced an empty UF2')
