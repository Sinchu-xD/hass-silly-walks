# Tests

## How to run

```
pip install -r requirements_test.txt
ruff check custom_components tests
pytest -q
```

Integration tests use `pytest-homeassistant-custom-component` (`hass`
fixture). Every test that sets up an entry requests `mock_upstream`
(`tests/conftest.py`), so the suite never touches the network.

## Fixtures

Scenes in `tests/fixtures/` are **synthetic**: invented rooms and people,
written by hand or by a small generator. Recordings of real homes show daily
routines and never enter this repo (ADR-0003). The message format follows
what was measured in `docs/upstream.md`.

Add a row in the same PR: what happens in the scene and what it proves.

| Fixture | What happens | What it proves |
|---|---|---|
| _none yet_ | | |
