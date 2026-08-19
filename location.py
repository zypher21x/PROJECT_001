import csv
import math


# Implements haversine formula to calculate distances given latitude and longitude.
def distance(latitude1, longitude1, latitude2, longitude2) -> float:
    # Earth's radius in kilometers.
    earth_radius = 6371.0

    # Convert all degrees to radians
    lat1_radians = math.radians(latitude1)
    lat2_radians = math.radians(latitude2)

    # Calculate differences in coordinates
    lat_difference = math.radians(latitude2 - latitude1)
    lon_difference = math.radians(longitude2 - longitude1)

    # Core mathematical steps
    half_lat_diff_sin = math.sin(lat_difference / 2)
    half_lon_diff_sin = math.sin(lon_difference / 2)

    square_of_half_chord = (
        half_lat_diff_sin**2
        + math.cos(lat1_radians) * math.cos(lat2_radians) * half_lon_diff_sin**2
    )

    angular_distance = 2 * math.atan2(
        math.sqrt(square_of_half_chord), math.sqrt(1 - square_of_half_chord)
    )

    # Final straight-line distance over the sphere
    total_distance = earth_radius * angular_distance
    return total_distance


# Creates a dictionary of airports with their coordinates.
def load_airports() -> dict:
    airport_locations = {}

    with open("airports.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            city = row["municipality"]
            latitude = float(row["latitude_deg"])
            longitude = float(row["longitude_deg"])

            airport_locations[city] = (latitude, longitude)
    return airport_locations


# Stores airports and coordinates.
airport_locations = load_airports()


# Quad drone service locations, warehouse and charging station coordinates.
quad_service_locations = {
    "Paris": {
        "warehouse": (48.8566, 2.3905),
        "charging_station": (48.8566, 2.3139),
    },
    "Geneva": {
        "warehouse": (46.2120, 6.1542),
        "charging_station": (46.1968, 6.1322),
    },
    "Mumbai": {
        "warehouse": (19.0140, 72.8200),
        "charging_station": (18.9060, 72.8200),
    },
    "Chennai": {
        "warehouse": (13.1074, 80.2400),
        "charging_station": (12.9726, 80.2400),
    },
    "Tokyo": {
        "warehouse": (35.6189, 139.8204),
        "charging_station": (35.7334, 139.6795),
    },
    "New_York": {
        "warehouse": (40.7827, -73.8476),
        "charging_station": (40.6428, -74.0322),
    },
    "Austin": {
        "warehouse": (30.3661, -97.7431),
        "charging_station": (30.1683, -97.7431),
    },
    "Dubai": {
        "warehouse": (25.2454, 55.3655),
        "charging_station": (25.0546, 55.1547),
    },
    "London": {
        "warehouse": (51.5073, 0.0600),
        "charging_station": (51.5073, -0.3156),
    },
    "Shanghai": {
        "warehouse": (31.3563, 121.4737),
        "charging_station": (31.1045, 121.4737),
    },
}


# Calculates distance to nearest airport, given a pair of coordinates.
def distance_to_nearest_airport(
    latitude: float, longitude: float
) -> tuple[str, float, float, float]:
    airport_name = None
    nearest_airport_distance = float("inf")
    for airport in airport_locations:
        airport_latitude, airport_longitude = airport_locations[airport]
        distance_to_compare = distance(
            latitude, longitude, airport_latitude, airport_longitude
        )
        if distance_to_compare < nearest_airport_distance:
            nearest_airport_distance = distance_to_compare
            airport_name = airport
            nearest_airport_latitude = airport_latitude
            nearest_airport_longitude = airport_longitude
    return (
        airport_name,
        nearest_airport_latitude,
        nearest_airport_longitude,
        nearest_airport_distance,
    )


# Calculates distance to nearest warehouse given a pair of coordinates.
def distance_to_nearest_warehouse(
    latitude: float, longitude: float
) -> (tuple[float, float], float):
    city_name = None
    nearest_warehouse_distance = float("inf")
    for key in quad_service_locations:
        wh_latitude, wh_longitude = quad_service_locations[key]["warehouse"]
        distance_to_compare = distance(latitude, longitude, wh_latitude, wh_longitude)
        if distance_to_compare < nearest_warehouse_distance:
            nearest_warehouse_distance = distance_to_compare
            city_name = key
    return quad_service_locations[city_name]["warehouse"], nearest_warehouse_distance


# Calculates distance to nearest charging station, given a pair of coordinates.
def distance_to_nearest_charging_station(
    latitude: float, longitude: float
) -> (tuple[float, float], float):
    city_name = None
    nearest_charging_station = float("inf")
    for key in quad_service_locations:
        cs_latitude, cs_longitude = quad_service_locations[key]["charging_station"]
        distance_to_compare = distance(latitude, longitude, cs_latitude, cs_longitude)
        if distance_to_compare < nearest_charging_station:
            nearest_charging_station = distance_to_compare
            city_name = key
    return quad_service_locations[city_name][
        "charging_station"
    ], nearest_charging_station
