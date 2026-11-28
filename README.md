# batterybrief

Linux laptop battery report using read-only power_supply data from sysfs.

## Features

- Discovers batteries through Linux power_supply sysfs
- Reports current capacity, design/full capacity and cycle count when available
- Calculates estimated battery health without writing to device files
- Works without root privileges on systems exposing battery telemetry

## Usage

```bash
python3 main.py --json
```

Python 3.10+; standard library only.

## Self-test

```bash
python3 main.py --self-test
```

The tool is read-only: it inspects local input and does not change system configuration.

## Files

- `main.py` — application and self-test.
- `assets/flow.svg` — animated project mark.
- `LICENSE` — MIT.

## License

MIT. See [LICENSE](LICENSE).
