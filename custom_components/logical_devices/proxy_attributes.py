"""Backing attributes that sensor-style proxies forward as their own."""

from typing import Any, Final

from homeassistant.components.sensor import (
    ATTR_LAST_RESET,
    ATTR_OPTIONS,
    ATTR_STATE_CLASS,
)
from homeassistant.const import (
    ATTR_ASSUMED_STATE,
    ATTR_ATTRIBUTION,
    ATTR_DEVICE_CLASS,
    ATTR_EDITABLE,
    ATTR_ENTITY_PICTURE,
    ATTR_FRIENDLY_NAME,
    ATTR_ICON,
    ATTR_RESTORED,
    ATTR_SUPPORTED_FEATURES,
    ATTR_UNIT_OF_MEASUREMENT,
)
from homeassistant.core import State

# Attributes Home Assistant derives from entity properties or registry settings.
# Proxies publish their own values for these, so forwarding the backing entity's
# copies would conflict with, or misreport, the proxy's identity and metadata.
MANAGED_ATTRIBUTES: Final = frozenset(
    {
        ATTR_ASSUMED_STATE,
        ATTR_ATTRIBUTION,
        ATTR_DEVICE_CLASS,
        ATTR_EDITABLE,
        ATTR_ENTITY_PICTURE,
        ATTR_FRIENDLY_NAME,
        ATTR_ICON,
        ATTR_LAST_RESET,
        ATTR_OPTIONS,
        ATTR_RESTORED,
        ATTR_STATE_CLASS,
        ATTR_SUPPORTED_FEATURES,
        ATTR_UNIT_OF_MEASUREMENT,
    }
)


def forwarded_attributes(state: State | None) -> dict[str, Any] | None:
    """Return the backing entity's integration-specific attributes.

    These are the extra state attributes the backing integration publishes, such
    as a disk's health details. Attributes Home Assistant manages for every entity
    are excluded.
    """
    if state is None:
        return None
    attributes = {
        name: value
        for name, value in state.attributes.items()
        if name not in MANAGED_ATTRIBUTES
    }
    return attributes or None
