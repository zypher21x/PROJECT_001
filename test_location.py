# Unit tests for location.py
import pytest

from location import (
    airport_locations,
    distance,
    distance_to_nearest_airport,
    distance_to_nearest_charging_station,
    distance_to_nearest_warehouse,
)


def test_distance_between_same_coordinates_is_zero():
    assert distance(13.0827, 80.2707, 13.0827, 80.2707) == pytest.approx(0)


def test_distance_chennai_to_paris():
    chennai_to_paris = distance(
        13.0827,
        80.2707,
        48.8566,
        2.3522,
    )

    assert chennai_to_paris == pytest.approx(8030, abs=20)


def test_nearest_airport_returns_consistent_coordinates():
    airport_name, airport_latitude, airport_longitude, airport_distance = (
        distance_to_nearest_airport(13.0827, 80.2707)
    )

    expected_latitude, expected_longitude = airport_locations[airport_name]

    assert airport_latitude == expected_latitude
    assert airport_longitude == expected_longitude


def test_nearest_airport_distance_is_correct():
    airport_name, airport_latitude, airport_longitude, airport_distance = (
        distance_to_nearest_airport(13.0827, 80.2707)
    )

    expected_distance = distance(
        13.0827,
        80.2707,
        airport_latitude,
        airport_longitude,
    )

    assert airport_distance == pytest.approx(expected_distance)


def test_nearest_warehouse_returns_valid_location():
    coordinates, warehouse_distance = distance_to_nearest_warehouse(
        35.6200,
        139.8200,
    )

    latitude, longitude = coordinates

    assert isinstance(latitude, float)
    assert isinstance(longitude, float)
    assert warehouse_distance >= 0


def test_nearest_charging_station_returns_valid_location():
    coordinates, station_distance = distance_to_nearest_charging_station(
        35.6200,
        139.8200,
    )

    latitude, longitude = coordinates

    assert isinstance(latitude, float)
    assert isinstance(longitude, float)
    assert station_distance >= 0
