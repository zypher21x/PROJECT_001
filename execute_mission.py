# Import modules and functions.
from exceptions import OutOfRangeError, PayloadTooHeavyError
from quad_drone import QuadDrone
from fleet_manager import analyze_mission
from fleet_manager import identify_drone_for_mission
from location import distance
from location import distance_to_nearest_airport
from location import distance_to_nearest_warehouse
from location import distance_to_nearest_charging_station
from mission import Mission


# Executes mission, given a mission object.
def execute_mission(mission: Mission) -> None:
    drone = identify_drone_for_mission(
        mission.source_latitude, mission.source_longitude, mission
    )
    # Calculate distances to be used.
    distance_to_source = distance(
        drone.latitude,
        drone.longitude,
        mission.source_latitude,
        mission.source_longitude,
    )

    mission_distance = distance(
        mission.source_latitude,
        mission.source_longitude,
        mission.destination_latitude,
        mission.destination_longitude,
    )

    ware_house_coordinates, back_to_warehouse_distance = distance_to_nearest_warehouse(
        drone.latitude, drone.longitude
    )

    warehouse_latitude, warehouse_longitude = ware_house_coordinates
    charging_station_coordinates, nearest_charging_station_distance = (
        distance_to_nearest_charging_station(drone.latitude, drone.longitude)
    )

    charging_station_latitude, charging_station_longitude = charging_station_coordinates
    _, distance_from_source_to_charging_station = distance_to_nearest_charging_station(
        mission.source_latitude, mission.source_longitude
    )

    _, distance_from_charging_station_to_destination = (
        distance_to_nearest_charging_station(
            mission.destination_latitude, mission.destination_longitude
        )
    )

    distance_from_charging_station_to_warehouse = distance(
        charging_station_latitude,
        charging_station_longitude,
        warehouse_latitude,
        warehouse_longitude,
    )

    # Stores which route the quad drone will take.
    route = mission_feasible(mission, drone)

    distance_from_destination_to_charging_station = (
        distance_from_charging_station_to_destination
    )

    destination_to_warehouse_distance = distance(
        mission.destination_latitude,
        mission.destination_longitude,
        warehouse_latitude,
        warehouse_longitude,
    )
    (
        source_airport_name,
        source_airport_latitude,
        source_airport_longitude,
        distance_to_source_airport,
    ) = distance_to_nearest_airport(mission.source_latitude, mission.source_longitude)

    (
        destination_airport_name,
        destination_airport_latitude,
        destination_airport_longitude,
        _,
    ) = distance_to_nearest_airport(
        mission.destination_latitude, mission.destination_longitude
    )

    fixed_wing_mission_distance = distance(
        source_airport_latitude,
        source_airport_longitude,
        destination_airport_latitude,
        destination_airport_longitude,
    )

    # If mission requires quad drone.
    if analyze_mission(mission) == "Quad drone":
        # For route 1.
        if route == 1:
            print(f"Quad {drone.unique_id} mission {mission.mission_id} initiated")
            drone.fly(distance_to_source)
            drone.update_position(mission.source_latitude, mission.source_longitude)
            drone.load(mission.payload)
            print(
                f"{drone.unique_id} arrived at source. Loaded payload of {mission.payload:.2f} kgs. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(mission_distance)
            drone.update_position(
                mission.destination_latitude, mission.destination_longitude
            )
            drone.unload(mission.payload)
            print(
                f"{drone.unique_id} arrived at destination. Payload delivered successfully. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(destination_to_warehouse_distance)
            drone.update_position(warehouse_latitude, warehouse_longitude)
            drone.recharge()
            print(f"Quad {drone.unique_id} mission: {mission.mission_id} successful")

        # For route 2.
        elif route == 2:
            print(f"Quad {drone.unique_id} mission {mission.mission_id} initiated")
            drone.fly(distance_to_source)
            drone.update_position(mission.source_latitude, mission.source_longitude)
            drone.load(mission.payload)
            print(
                f"{drone.unique_id} arrived at source. Loaded payload of {mission.payload:.2f} kgs. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(distance_from_source_to_charging_station)
            drone.update_position(charging_station_latitude, charging_station_longitude)
            drone.recharge()
            print(f"{drone.unique_id} successfully recharged at charging station.")
            drone.fly(distance_from_charging_station_to_destination)
            drone.update_position(
                mission.destination_latitude, mission.destination_longitude
            )
            drone.unload(mission.payload)
            print(
                f"{drone.unique_id} arrived at destination. Payload delivered successfully. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(destination_to_warehouse_distance)
            drone.update_position(warehouse_latitude, warehouse_longitude)
            drone.recharge()
            print(f"Quad {drone.unique_id} mission: {mission.mission_id} successful")

        # For route 3.
        elif route == 3:
            print(f"Quad {drone.unique_id} mission {mission.mission_id} initiated")
            drone.fly(nearest_charging_station_distance)
            drone.update_position(charging_station_latitude, charging_station_longitude)
            drone.recharge()
            print(f"{drone.unique_id} successfully recharged at charging station.")
            drone.fly(distance_from_source_to_charging_station)
            drone.update_position(mission.source_latitude, mission.source_longitude)
            drone.load(mission.payload)
            print(
                f"{drone.unique_id} arrived at source. Loaded payload of {mission.payload:.2f} kgs. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(distance_from_source_to_charging_station)
            drone.update_position(charging_station_latitude, charging_station_longitude)
            drone.recharge()
            print(
                f"Drone {drone.unique_id} successfully recharged at charging station."
            )
            drone.fly(distance_from_charging_station_to_destination)
            drone.update_position(
                mission.destination_latitude, mission.destination_longitude
            )
            drone.unload(mission.payload)
            print(
                f"{drone.unique_id} arrived at destination. Payload delivered successfully. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(distance_from_destination_to_charging_station)
            drone.update_position(charging_station_latitude, charging_station_longitude)
            drone.recharge()
            print(
                f"Drone {drone.unique_id} successfully recharged at charging station."
            )
            drone.fly(distance_from_charging_station_to_warehouse)
            drone.update_position(warehouse_latitude, warehouse_longitude)
            drone.recharge()
            print(f"Quad {drone.unique_id} mission: {mission.mission_id} successful")
        else:
            raise OutOfRangeError(
                "Sorry, the mission's range exceeds the drone's range"
            )

    # If mission requires fixed wing drone.
    if analyze_mission(mission) == "Fixed wing drone":
        try:
            print(
                f"Fixed wing drone {drone.unique_id} mission {mission.mission_id} initiated."
            )
            drone.fly(distance_to_source_airport)
            drone.update_position(source_airport_latitude, source_airport_longitude)
            drone.recharge()
            drone.load(mission.payload)
            print(
                f"Arrived at {source_airport_name} international airport. Loaded payload of {mission.payload:.2f} kgs. {drone.battery_percent:.2f}% battery left."
            )
            drone.fly(fixed_wing_mission_distance)
            drone.update_position(
                destination_airport_latitude, destination_airport_longitude
            )
            drone.unload(mission.payload)
            print(
                f"Fixed wing drone {drone.unique_id} mission {mission.mission_id} successful. Payload delivered at {destination_airport_name} international airport. {drone.battery_percent:.2f}% battery left."
            )
            drone.recharge()
        except OutOfRangeError:
            print("Sorry, mission's range exceeds the drone's range")
        except PayloadTooHeavyError:
            print("Sorry, payload is too heavy for the drone.")


# Chooses recharge points given a mission and drone.
def mission_feasible(mission: Mission, drone: QuadDrone) -> int:
    # Calculate distances to be used.
    source_latitude = mission.source_latitude
    source_longitude = mission.source_longitude
    destination_latitude = mission.destination_latitude
    destination_longitude = mission.destination_longitude

    ware_house_coordinates, _ = distance_to_nearest_warehouse(
        drone.latitude, drone.longitude
    )

    warehouse_latitude, warehouse_longitude = ware_house_coordinates
    charging_station_coordinates, _ = distance_to_nearest_charging_station(
        drone.latitude, drone.longitude
    )

    charging_station_latitude, charging_station_longitude = charging_station_coordinates

    warehouse_to_charging_station_distance = distance(
        warehouse_latitude,
        warehouse_longitude,
        charging_station_latitude,
        charging_station_longitude,
    )

    charging_station_to_source_distance = distance(
        charging_station_latitude,
        charging_station_longitude,
        source_latitude,
        source_longitude,
    )

    source_to_destination_distance = distance(
        source_latitude, source_longitude, destination_latitude, destination_longitude
    )

    destination_to_warehouse_distance = distance(
        destination_latitude,
        destination_longitude,
        warehouse_latitude,
        warehouse_longitude,
    )

    warehouse_to_source_distance = distance(
        warehouse_latitude, warehouse_longitude, source_latitude, source_longitude
    )

    charging_station_to_destination_distance = distance(
        charging_station_latitude,
        charging_station_longitude,
        destination_latitude,
        destination_longitude,
    )

    destination_to_charging_station_distance = charging_station_to_destination_distance
    total_range = 150

    # Check for route with no recharge.
    def direct_route() -> bool:
        remaining_range = drone.estimate_range()
        if warehouse_to_source_distance > remaining_range:
            return False

        remaining_range -= warehouse_to_source_distance

        if source_to_destination_distance > remaining_range:
            return False

        remaining_range -= source_to_destination_distance

        if destination_to_warehouse_distance > remaining_range:
            return False

        return True

    # Check for route with single recharge.
    def route_with_recharge() -> bool:
        remaining_range = drone.estimate_range()
        if warehouse_to_charging_station_distance > remaining_range:
            return

        remaining_range -= warehouse_to_charging_station_distance
        remaining_range = total_range

        if charging_station_to_source_distance > remaining_range:
            return False

        remaining_range -= charging_station_to_source_distance

        if source_to_destination_distance > remaining_range:
            return False

        remaining_range -= source_to_destination_distance

        if destination_to_charging_station_distance > remaining_range:
            return False

        remaining_range -= charging_station_to_destination_distance
        remaining_range = total_range

        return True

    # Check for a route with many recharges.
    def mission_with_recharge() -> bool:
        remaining_range = drone.estimate_range()
        if warehouse_to_source_distance > remaining_range:
            return False

        remaining_range -= warehouse_to_source_distance

        if charging_station_to_source_distance > remaining_range:
            return False

        remaining_range -= charging_station_to_source_distance
        remaining_range = total_range

        if charging_station_to_destination_distance > remaining_range:
            return False

        remaining_range -= charging_station_to_destination_distance
        remaining_range = total_range

        if destination_to_warehouse_distance > remaining_range:
            return False

        return True

    if direct_route():
        return 1
    elif mission_with_recharge():
        return 2
    elif route_with_recharge():
        return 3
    else:
        return 0
