# transponder

[![PyPI](https://img.shields.io/pypi/v/transponder.svg)](https://pypi.org/project/transponder/)
[![Python Versions](https://img.shields.io/pypi/pyversions/transponder.svg)](https://pypi.org/project/transponder/)
[![CI](https://github.com/coldbricks/transponder/actions/workflows/ci.yml/badge.svg)](https://github.com/coldbricks/transponder/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

State broadcasting for Python. Keep a state dict and emit snapshots to registered listeners whenever it changes — a minimal observer for live status.

## Install

```bash
pip install transponder
```

## Quickstart

```python
from transponder import Transponder

seen = []
t = Transponder({"alt": 0})
t.subscribe(lambda s: seen.append(dict(s)))
t.update(alt=1000, squawk="1200")
assert seen[-1]["alt"] == 1000
assert t.state["squawk"] == "1200"
```

## Why this exists

- Lightweight observer without a framework
- Thread-safe updates with deep-copied snapshots
- Subscribe returns an unsubscribe callable

## API

| Symbol | Description |
|--------|-------------|
| `Transponder(initial=None)` | State holder + broadcaster |
| `subscribe(listener)` | Register; returns unsubscribe |
| `update(**kwargs)` | Merge keys; notify if changed |
| `replace(new_state)` | Replace entire state; notify if changed |
| `state` | Deep copy of current state |

## Related packages

Part of the coldbricks micro-library suite (small, typed, zero-dependency helpers):

| Package | Role |
|---------|------|
| [`buzzkill`](https://github.com/coldbricks/buzzkill) | Guaranteed shutdown callbacks |
| [`aftercare`](https://github.com/coldbricks/aftercare) | Reverse-order teardown |
| [`fluffer`](https://github.com/coldbricks/fluffer) | Startup pre-warm |
| [`edging`](https://github.com/coldbricks/edging) | Token-bucket rate limit |
| [`readback`](https://github.com/coldbricks/readback) | Echo-confirmation validation |
| [`hearback`](https://github.com/coldbricks/hearback) | Output re-validation decorator |
| [`agecheck`](https://github.com/coldbricks/agecheck) | Timezone-correct age thresholds |
| **transponder** | State broadcast on change |

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
mypy src
```

## Roadmap

This is an early **0.1.0** release (Alpha) with active development planned:

- Filtered subscriptions by key
- Async listeners
- Wire-format codecs for network broadcast

## License

MIT © Coldbricks — coldbricks@gmail.com
