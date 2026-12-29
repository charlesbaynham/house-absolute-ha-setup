"""packages/internet_lockdown.yaml against a stand-in for homeserver's kill switch."""

from pathlib import Path

import pytest
from homeassistant.setup import async_setup_component
from homeassistant.util.yaml import load_yaml_dict

PACKAGE = Path(__file__).resolve().parents[2] / "packages/internet_lockdown.yaml"
LOCK, DARK = "switch.internet_lockdown", "switch.internet_full_dark"


@pytest.fixture
async def lockdown(hass, tmp_path):
    mode = tmp_path / "mode"
    mode.write_text("off\n")
    fake = tmp_path / "internet_lockdown.sh"
    fake.write_text(f'#!/bin/sh\n[ -e {mode} ] || exit 255\n'
                    f'[ "$1" = status ] || echo "$1" >{mode}\ncat {mode}\n')
    fake.chmod(0o755)
    package = tmp_path / "package.yaml"
    package.write_text(PACKAGE.read_text().replace("/config/internet_lockdown.sh", str(fake)))
    config = load_yaml_dict(str(package))
    await async_setup_component(hass, "homeassistant", {})
    assert await async_setup_component(hass, "command_line", config)
    assert await async_setup_component(hass, "automation", config)
    await hass.async_block_till_done(wait_background_tasks=True)
    await refresh(hass)

    async def call(action, entity):
        await hass.services.async_call("switch", action, {"entity_id": entity}, blocking=True)
        await hass.async_block_till_done(wait_background_tasks=True)
        return mode.read_text().strip(), hass.states.get(LOCK).state, hass.states.get(DARK).state

    call.mode = mode
    return call


async def refresh(hass):
    await hass.services.async_call(
        "homeassistant", "update_entity", {"entity_id": [LOCK, DARK]}, blocking=True)
    await hass.async_block_till_done(wait_background_tasks=True)


async def test_modes(hass, lockdown):
    assert (hass.states.get(LOCK).state, hass.states.get(DARK).state) == ("off", "off")
    assert await lockdown("turn_on", LOCK) == ("headscale", "on", "off")
    assert await lockdown("turn_on", DARK) == ("dark", "on", "on")
    assert await lockdown("turn_off", DARK) == ("headscale", "on", "off")
    assert await lockdown("turn_on", DARK) == ("dark", "on", "on")
    assert await lockdown("turn_off", LOCK) == ("off", "off", "off")


async def test_no_answer_is_unavailable_not_off(hass, lockdown):
    await lockdown("turn_on", LOCK)
    lockdown.mode.unlink()
    await refresh(hass)
    assert hass.states.get(LOCK).state == hass.states.get(DARK).state == "unavailable"
