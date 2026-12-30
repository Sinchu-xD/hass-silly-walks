"""Fusion, tracking and place logic in pure Python (ADR-0003).

No Home Assistant imports and no clock: the caller passes the time in, so a
recording replays exactly like the live stream.
"""
