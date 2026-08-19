# Unit tests for fleet_manager.py
import pytest

from exceptions import (
    OutOfRangeError,
    PayloadTooHeavyError,
)
from fleet_manager import (
    analyze_mission,
    identify_drone_for_mission,
    initialize_fixed_wing_drones,
    initialize_quad_drones,
)
from mission import Mission


initialize_fixed_wing_drones()
initialize_quad_drones()


def make_mission(
    payload,
    source_latitude,
    source_longitude,
    destination_latitude,
    destination_longitude,
):
    return Mission(
        mission_id="TEST-001",
        source_latitude=source_latitude,
        source_longitude=source_longitude,
        destination_latitude=destination_latitude,
        destination_longitude=destination_longitude,
        payload=payload,
        express=False,
    )


def test_short_light_mission_uses_quad():
    mission = make_mission(
        payload=10,
        source_latitude=35.6200,
        source_longitude=139.8200,
        destination_latitude=35.6500,
        destination_longitude=139.7500,
    )

    assert analyze_mission(mission) == "Quad drone"


def test_heavy_mission_uses_fixed_wing():
    mission = make_mission(
        payload=500,
        source_latitude=35.6200,
        source_longitude=139.8200,
        destination_latitude=35.6500,
        destination_longitude=139.7500,
    )

    assert analyze_mission(mission) == "Fixed wing drone"


def test_long_distance_mission_uses_fixed_wing():
    mission = make_mission(
        payload=10,
        source_latitude=13.0827,
        source_longitude=80.2707,
        destination_latitude=48.8566,
        destination_longitude=2.3522,
    )

    assert analyze_mission(mission) == "Fixed wing drone"


def test_mission_over_15000_km_raises_error():
    mission = make_mission(
        payload=500,
        source_latitude=-33.8688,
        source_longitude=151.2093,
        destination_latitude=48.8566,
        destination_longitude=2.3522,
    )

    with pytest.raises(OutOfRangeError):
        analyze_mission(mission)


def test_payload_over_1000_kg_raises_error():
    mission = make_mission(
        payload=1001,
        source_latitude=35.6200,
        source_longitude=139.8200,
        destination_latitude=35.6500,
        destination_longitude=139.7500,
    )

    with pytest.raises(PayloadTooHeavyError):
        analyze_mission(mission)


def test_fixed_wing_drone_is_selected():
    mission = make_mission(
        payload=500,
        source_latitude=13.0827,
        source_longitude=80.2707,
        destination_latitude=48.8566,
        destination_longitude=2.3522,
    )

    drone = identify_drone_for_mission(
        mission.source_latitude,
        mission.source_longitude,
        mission,
    )

    assert drone is not None
    assert drone.unique_id.startswith("FW-")


def test_quad_drone_is_selected():
    mission = make_mission(
        payload=10,
        source_latitude=35.6200,
        source_longitude=139.8200,
        destination_latitude=35.6500,
        destination_longitude=139.7500,
    )

    drone = identify_drone_for_mission(
        mission.source_latitude,
        mission.source_longitude,
        mission,
    )

    assert drone is not None
    assert drone.unique_id.startswith("QD-")
