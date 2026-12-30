# ADR-0003: The logic is pure Python and replays recordings

- **Status:** Accepted
- **Date:** 2026-12-30

## Context

Every rule that looked right on paper failed on some night of real data. A
change to the logic also needs a Home Assistant restart to try, which is slow
and disturbs the house.

## Decision

- Fusion, tracking and place logic live in `engine/`. It imports nothing from
  `homeassistant` and nothing above `engine/`
  (`tests/test_engine_boundary.py` checks this).
- The engine never reads a clock. The caller passes the time with every
  update, so a recording gives the same result as the live stream.
- The steps are separate and testable alone: transform sensor coordinates to
  the floor plan, merge sightings of the same person by different sensors,
  link them to paths, update the places.
- Rules are changed against recordings first, then on a live system.
- Recordings of real homes are private. The repo contains only synthetic
  scenes with invented rooms.

## Consequences

- A bug report can come with a recorded scene and becomes a test.
- Accuracy figures from private recordings may be quoted in issues, the data
  behind them may not be published.
