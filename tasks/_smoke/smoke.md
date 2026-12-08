---
title: Smoke test - multiply
allowed: calc.py, test_calc.py
checks: python -m pytest -q test_calc.py
tier: free
---
Add a function `multiply(a, b)` to calc.py (keep `add`), and add two pytest tests for it in test_calc.py.
Run `python -m pytest -q test_calc.py` until it passes.
