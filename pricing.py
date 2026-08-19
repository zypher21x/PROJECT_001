from exceptions import PayloadTooHeavyError
from location import distance
from mission import MissionRequest
from fleet_manager import analyze_mission


# Calculates price of mission.
def calculate_price(_mission: MissionRequest) -> float:
    payload = _mission.payload
    source_latitude = _mission.source_latitude
    source_longitude = _mission.source_longitude
    destination_latitude = _mission.destination_latitude
    destination_longitude = _mission.destination_longitude
    express = _mission.express

    mission_distance = distance(
        source_latitude, source_longitude, destination_latitude, destination_longitude
    )

    if analyze_mission(_mission) == "Fixed wing drone":
        if payload < 50:
            price = mission_distance * payload * 1.5
        elif 50 <= payload < 100:
            price = mission_distance * payload * 0.25
        elif 100 <= payload <= 1000:
            price = mission_distance * payload * 0.05
        elif payload > 1000:
            raise PayloadTooHeavyError("Payload too heavy.")
        if express:
            price *= 1.25
    else:
        price = mission_distance * 10 + payload * 5

    return price
