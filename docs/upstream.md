# Upstream facts

Measured facts about every external system this repo talks to: endpoints,
file formats, units, update cadence, limits, quirks. Agents read this file
before they touch anything that depends on an upstream, and every lookup
table or constant in the code cites a line here, a URL or a fixture.

Write what you **measured**, with the date and how (command, file), not what
a documentation page promises. When the upstream changes, add a dated entry
instead of rewriting history.

## Shelly Presence Gen4 (S4SN-0U61X)

- **Measured:** 2026-12-20 to 2026-12-30, four devices, firmware 2.2.2,
  permanently recorded with a small WebSocket client.
- **Endpoint:** `ws://<host>/rpc`. `Presence.LiveTrack` switches the position
  stream on. It arrives as `NotifyEvent` with component `presence`, event
  `track`.
- **Format and units:** one object per person with `id`, `x`, `y`, `z` in
  metres from the sensor. `x` is sideways, positive to the right as seen in
  the viewing direction; `y` is the distance forward.
- **Cadence and limits:** about one event per second while someone is seen.
  Live tracking runs for 60 s per call and has to be renewed; renewing every
  45 s ran for ten days. At most 6 people (`num_tracks`).
- **Next to Home Assistant:** the stream ran for ten days on a separate
  connection while Home Assistant's Shelly integration used the same devices.
- **Quirks:**
  - Nobody seen means no event, not an empty one. Silence and "offline" look
    the same on the stream; the connection has to be watched separately.
  - A person lying still can stay invisible for tens of minutes, even with the
    highest sensitivity.
  - `id` changes when a person is lost and found again.
  - 99 % of the positions of one device lay within 59 degrees of the viewing
    direction. Next to the sensor there is a blind angle.
  - Two devices disagree by 0.4 to 0.7 m about a walking person.
  - Lying people are reported towards the foot of the bed.
  - A bundle of cables can appear as a person who never moves.
- **Not available through Home Assistant:** `aioshelly` does not map
  `Presence.LiveTrack`
  ([aioshelly #1420](https://github.com/home-assistant-libs/aioshelly/issues/1420),
  read on 2026-12-30).
