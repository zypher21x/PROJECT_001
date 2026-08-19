# Import functions and modules.
from drone import Drone
from exceptions import (
    OutOfRangeError,
    PayloadTooHeavyError,
    QuadNotAvailableInCityError,
    NoDroneAvailableError
)
from fixed_wing_drone import FixedWingDrone
from location import distance, distance_to_nearest_warehouse
from location import airport_locations, quad_service_locations
from mission import Mission
from quad_drone import QuadDrone


# Create empty lists to store objects once initiated.
fixed_drone_fleet = []
quad_drone_fleet = []


def main():
    initialize_fixed_wing_drones()
    initialize_quad_drones()


def initialize_fixed_wing_drones() -> None:
    cities = [
        "Chennai",
        "Adelaide",
        "Shanghai",
        "Busan",
        "Abu Dhabi",
        "Taipei",
        "Zurich",
        "Lisbon",
        "Rome",
        "Prague",
        "Budapest",
        "Paris",
        "Miami",
        "Seattle",
        "Houston",
    ]
    i = 1
    for city in cities:
        unique_id = f"FW-0{i}"
        latitude, longitude = airport_locations[city]
        fixed_winger = FixedWingDrone(unique_id, latitude, longitude)
        fixed_drone_fleet.append(fixed_winger)
        i += 1


def initialize_quad_drones() -> None:
    for location in quad_service_locations:
        for i in range(1, 5):
            unique_id = f"QD-{location}-{i}"
            latitude, longitude = quad_service_locations[location]["warehouse"]
            quad_drone = QuadDrone(unique_id, latitude, longitude)
            quad_drone_fleet.append(quad_drone)


# Counter for mission's unique id.
mission_counter = 1


def initialize_mission(
    payload: float,
    source_latitude: float,
    source_longitude: float,
    destination_latitude: float,
    destination_longitude: float,
    express: bool,
) -> Mission:

    global mission_counter

    mission_id = f"MI-00{mission_counter}"

    mission = Mission(
        mission_id,
        source_latitude,
        source_longitude,
        destination_latitude,
        destination_longitude,
        payload,
        express,
    )

    mission_counter += 1

    return mission


# Analyzes mission and returns drone type best suited for mission.
def analyze_mission(mission: Mission) -> str:
    mission_distance = distance(
        mission.source_latitude,
        mission.source_longitude,
        mission.destination_latitude,
        mission.destination_longitude,
    )
    distance_to_warehouse = distance_to_nearest_warehouse(
        mission.source_latitude, mission.source_longitude
    )
    x, warehouse_distance = distance_to_warehouse
    if mission_distance > 15000:
        raise OutOfRangeError("Sorry, distance of mission is too long to complete")
    elif mission.payload > 1000:
        raise PayloadTooHeavyError(
            "Sorry, we can only deliver payloads less than 1,000 kgs"
        )
    elif mission_distance > 150 or mission.payload > 25:
        return f"Fixed wing drone"
    elif (
        mission_distance <= 150 and mission.payload <= 25 and warehouse_distance <= 150
    ):
        return f"Quad drone"
    elif mission_distance <= 150 and mission.payload <= 25 and warehouse_distance > 150:
        raise QuadNotAvailableInCityError(
            f"Nearest warehouse distance: {warehouse_distance} km"
        )


# Selects nearest object available for the mission.
def identify_drone_for_mission(
    source_latitude: float, source_longitude: float, mission: Mission
) -> Drone:
    drone_type = analyze_mission(mission)
    if drone_type == "Fixed wing drone":
        nearest_drone_distance = float("inf")
        unique_object = None
        for drone in fixed_drone_fleet:
            benchmark_distance = distance(
                source_latitude, source_longitude, drone.latitude, drone.longitude
            )
            if benchmark_distance < nearest_drone_distance and drone.is_available():
                nearest_drone_distance = benchmark_distance
                unique_object = drone
            if unique_object is None:
                raise NoDroneAvailableError()
        return unique_object
    elif drone_type == "Quad drone":
        nearest_drone_distance = float("inf")
        unique_object = None
        for drone in quad_drone_fleet:
            benchmark_distance = distance(
                source_latitude, source_longitude, drone.latitude, drone.longitude
            )
            if benchmark_distance < nearest_drone_distance and drone.is_available():
                nearest_drone_distance = benchmark_distance
                unique_object = drone
            if unique_object is None:
                raise NoDroneAvailableError()
        return unique_object
    else:
        raise NoDroneAvailableError()

if __name__ == "__main__":
    main()
