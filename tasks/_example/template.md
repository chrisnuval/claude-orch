---
title: One sentence: what this task delivers
allowed: path/to/module.py, tests/test_module.py
forbidden: app.py, config.py
checks: python -m pytest -q -p no:cacheprovider | python -m ruff check .
tier: cheap
---
Read `docs/<design or plan>.md` (the section that covers this) and `path/to/module.py` first.

## Add
- `function_name(arg: type, ...) -> type` in `path/to/module.py`: what it does, with the exact values
  (limits, formats, error messages). One bullet per behaviour.

## Tests (`tests/test_module.py`)
- `test_name_says_the_behaviour`: given X, expect exactly Y.
- Edge cases to cover: empty input, the limit and one past it, a failure that must leave nothing half-written.

## Do not
- Change anything outside the allowed files, weaken existing tests, or add dependencies.
