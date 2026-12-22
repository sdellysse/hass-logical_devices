"""Tests for the backing attributes proxies forward."""

from homeassistant.core import State

from custom_components.logical_devices.proxy_attributes import (
    MANAGED_ATTRIBUTES,
    forwarded_attributes,
)


def test_forwards_integration_attributes_and_drops_managed_ones() -> None:
    """Integration attributes pass through; Home Assistant-managed ones do not."""
    managed = dict.fromkeys(MANAGED_ATTRIBUTES, "backing value")
    state = State(
        "sensor.pool",
        "1.02",
        {**managed, "health": "ONLINE", "pool": "zstorage", "size_gib": 9184},
    )

    assert forwarded_attributes(state) == {
        "health": "ONLINE",
        "pool": "zstorage",
        "size_gib": 9184,
    }


def test_returns_none_without_a_state_or_extra_attributes() -> None:
    """A missing state, or one with only managed attributes, forwards nothing."""
    assert forwarded_attributes(None) is None
    state = State(
        "sensor.voltage",
        "118",
        {"friendly_name": "Voltage", "unit_of_measurement": "V"},
    )
    assert forwarded_attributes(state) is None
