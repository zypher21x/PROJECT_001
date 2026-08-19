from exceptions import NoDroneAvailableError
from execute_mission import execute_mission
from fleet_manager import (
    initialize_fixed_wing_drones,
    initialize_quad_drones,
    initialize_mission,
    analyze_mission,
)
from location import distance, distance_to_nearest_airport
from mission import Mission, MissionRequest
from pricing import calculate_price
import sys


# This is the only user interface file.
def main():
    initialize_fixed_wing_drones()
    initialize_quad_drones()

    mission_request = get_user_input()
    price = calculate_price(mission_request)
    # I need only airport names, so, I'm using random variable names for unpacking other data.
    (source_airport_name, a, b, c) = distance_to_nearest_airport(
        mission_request.source_latitude, mission_request.source_longitude
    )

    (
        destination_airport_name,
        x,
        y,
        z,
    ) = distance_to_nearest_airport(
        mission_request.destination_latitude, mission_request.destination_longitude
    )

    price_confirmation = input(f"The mission's cost will be {price:.2f} Indian rupees, Please confirm: ")
    mission = initialize_mission(
        mission_request.payload,
        mission_request.source_latitude,
        mission_request.source_longitude,
        mission_request.destination_latitude,
        mission_request.destination_longitude,
        mission_request.express,
    )
    try:
        if analyze_mission(mission_request) == "Fixed wing drone":
            response = input (
                f"Please deposit your payload at:\n {source_airport_name} international airport\n and pick it up from:\n {destination_airport_name} international airport. Please confirm: "
            )
            if response.lower() in ["yes", "y", "okay", "sure", "ok"] and price_confirmation.lower() in ["yes", "y", "okay", "sure", "ok"]:
                execute_mission(mission)
            else:
                sys.exit(1)
        elif analyze_mission(mission_request) == "Quad drone":
            if price_confirmation.lower() in ["yes", "y", "okay", "sure", "ok"]:
                execute_mission(mission)
            else:
                sys.exit(1)
    except NoDroneAvailableError:
        print("Sorry, we have no drones available to carry out the mission.")
        sys.exit(1)


def get_user_input() -> MissionRequest:
    payload = float(input("Please specify, in kilograms, the weight of the package: "))
    if payload < 0:
        raise ValueError("Payload cannot be less than 0")
    source_latitude = float(input("Your latitude: "))
    source_longitude = float(input("Your longitude: "))
    destination_latitude = float(input("Destination latitude: "))
    destination_longitude = float(input("Destination longitude: "))
    express = False

    if (
        payload > 25
        or distance(
            source_latitude,
            source_longitude,
            destination_latitude,
            destination_longitude,
        )
        > 150
    ):
        express_ = input("Do you want express delivery?: ")
        if express_ in ["Yes", "Y", "yes", "y"]:
            express = True
    mission_request = MissionRequest(
        payload,
        source_latitude,
        source_longitude,
        destination_latitude,
        destination_longitude,
        express,
    )
    return mission_request


if __name__ == "__main__":
    main()
