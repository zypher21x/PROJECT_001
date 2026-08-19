# Unit tests for pricing.py
import pytest

from mission import MissionRequest
from pricing import calculate_price
from exceptions import PayloadTooHeavyError
from location import distance


# Coordinates far enough apart to require a fixed-wing drone.
SOURCE_LATITUDE = 13.0827
SOURCE_LONGITUDE = 80.2707

DESTINATION_LATITUDE = 48.8566
DESTINATION_LONGITUDE = 2.3522


def make_mission(payload, express=False):
    return MissionRequest(
        payload=payload,
        source_latitude=SOURCE_LATITUDE,
        source_longitude=SOURCE_LONGITUDE,
        destination_latitude=DESTINATION_LATITUDE,
        destination_longitude=DESTINATION_LONGITUDE,
        express=express,
    )


def test_quad_drone_pricing():
    mission = MissionRequest(
        payload=10,
        source_latitude=35.6200,
        source_longitude=139.8200,
        destination_latitude=35.6500,
        destination_longitude=139.7500,
        express=False,
    )

    mission_distance = distance(
        mission.source_latitude,
        mission.source_longitude,
        mission.destination_latitude,
        mission.destination_longitude,
    )

    expected_price = mission_distance * 10 + 10 * 5

    assert calculate_price(mission) == pytest.approx(expected_price)


def test_quad_drone_with_real_number():
    mission = MissionRequest(
        payload=1,
        source_latitude=35.6200,
        source_longitude=139.8200,
        destination_latitude=35.6500,
        destination_longitude=139.7500,
        express=False,
    )

    mission_distance = distance(
        35.6200,
        139.8200,
        35.6500,
        139.7500
    )

    expected_price = 76.51758

    assert calculate_price(mission) == pytest.approx(expected_price)



def test_fixed_wing_under_50_kg():
    mission = make_mission(25)

    mission_distance = distance(
        SOURCE_LATITUDE,
        SOURCE_LONGITUDE,
        DESTINATION_LATITUDE,
        DESTINATION_LONGITUDE,
    )

    expected_price = mission_distance * 25 * 1.5

    assert calculate_price(mission) == pytest.approx(expected_price)


def test_fixed_wing_50_kg_tier():
    mission = make_mission(50)

    mission_distance = distance(
        SOURCE_LATITUDE,
        SOURCE_LONGITUDE,
        DESTINATION_LATITUDE,
        DESTINATION_LONGITUDE,
    )

    expected_price = mission_distance * 50 * 0.25

    assert calculate_price(mission) == pytest.approx(expected_price)


def test_fixed_wing_100_kg_tier():
    mission = make_mission(100)

    mission_distance = distance(
        SOURCE_LATITUDE,
        SOURCE_LONGITUDE,
        DESTINATION_LATITUDE,
        DESTINATION_LONGITUDE,
    )

    expected_price = mission_distance * 100 * 0.05

    assert calculate_price(mission) == pytest.approx(expected_price)


def test_fixed_wing_1000_kg_tier():
    mission = make_mission(1000)

    mission_distance = distance(
        SOURCE_LATITUDE,
        SOURCE_LONGITUDE,
        DESTINATION_LATITUDE,
        DESTINATION_LONGITUDE,
    )

    expected_price = mission_distance * 1000 * 0.05

    assert calculate_price(mission) == pytest.approx(expected_price)


def test_fixed_winger_with_real_number():
    mission = make_mission(750)

    expected_price = 301335.720599

    assert calculate_price(mission) == pytest.approx(expected_price)


def test_express_fixed_wing_pricing():
    normal_mission = make_mission(100)
    express_mission = make_mission(100, express=True)

    normal_price = calculate_price(normal_mission)
    express_price = calculate_price(express_mission)

    assert express_price == pytest.approx(normal_price * 1.25)


def test_payload_over_1000_kg():
    mission = make_mission(1001)

    with pytest.raises(PayloadTooHeavyError):
        calculate_price(mission)
