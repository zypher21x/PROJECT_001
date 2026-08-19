# Unit tests for execute_mission.py
import pytest

from execute_mission import execute_mission
from fleet_manager import (
    fixed_drone_fleet,
    quad_drone_fleet,
    identify_drone_for_mission,
    initialize_fixed_wing_drones,
    initialize_quad_drones,
)
from location import distance_to_nearest_airport
from mission import Mission


@pytest.fixture
def fresh_fleets():
    fixed_drone_fleet.clear()
    quad_drone_fleet.clear()

    initialize_fixed_wing_drones()
    initialize_quad_drones()


def test_direct_quad_mission(fresh_fleets):
    mission = Mission(
        "TEST-001",
        35.6200,
        139.8200,
        35.6500,
        139.7500,
        10,
        False,
    )

    drone = identify_drone_for_mission(
        mission.source_latitude,
        mission.source_longitude,
        mission,
    )

    execute_mission(mission)

    assert drone.current_payload == 0
    assert drone.battery_percent == pytest.approx(100)
    assert drone.is_available()


def test_quad_mission_with_recharge(fresh_fleets):
    mission = Mission(
        "TEST-002",
        35.6200,
        139.8200,
        35.7000,
        139.5000,
        10,
        False,
    )

    drone = identify_drone_for_mission(
        mission.source_latitude,
        mission.source_longitude,
        mission,
    )

    execute_mission(mission)

    assert drone.current_payload == 0
    assert drone.battery_percent == pytest.approx(100)
    assert drone.is_available()


def test_fixed_wing_mission(fresh_fleets):
    mission = Mission(
        "TEST-003",
        13.0827,
        80.2707,
        48.8566,
        2.3522,
        500,
        True,
    )

    drone = identify_drone_for_mission(
        mission.source_latitude,
        mission.source_longitude,
        mission,
    )

    (
        _,
        destination_airport_latitude,
        destination_airport_longitude,
        _,
    ) = distance_to_nearest_airport(
        mission.destination_latitude,
        mission.destination_longitude,
    )

    execute_mission(mission)

    assert drone.current_payload == 0
    assert drone.battery_percent == pytest.approx(100)
    assert drone.latitude == pytest.approx(destination_airport_latitude)
    assert drone.longitude == pytest.approx(destination_airport_longitude)
    assert drone.is_available()
