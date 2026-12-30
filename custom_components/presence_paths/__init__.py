"""The Presence Paths integration."""

from __future__ import annotations

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .coordinator import IntegrationConfigEntry, IntegrationCoordinator, IntegrationData

# Platforms are added by the issues that implement them.
PLATFORMS: list[Platform] = []


async def async_setup_entry(hass: HomeAssistant, entry: IntegrationConfigEntry) -> bool:
    """Set up Presence Paths from a config entry."""
    coordinator = IntegrationCoordinator(hass, entry)
    # A sensor that is offline must not block setup: its places are unknown
    # until it answers (ADR-0004), so there is no first refresh to wait for.
    entry.runtime_data = IntegrationData(coordinator=coordinator)

    entry.async_on_unload(entry.add_update_listener(_async_update_listener))
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: HomeAssistant, entry: IntegrationConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def _async_update_listener(
    hass: HomeAssistant, entry: IntegrationConfigEntry
) -> None:
    """Reload the entry so a changed floor takes effect."""
    await hass.config_entries.async_reload(entry.entry_id)
