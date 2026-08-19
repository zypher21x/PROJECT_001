from drone import Drone
from exceptions import BatteryTooLowError


# sub class fixed wing drone, inherits from parent Drone class.
class FixedWingDrone(Drone):
    def __init__(
        self,
        unique_id: str,
        latitude: float,
        longitude: float,
        battery_percent: float = 100,
        max_range: int = 15000,
        max_payload: int = 1000,
        current_payload: float = 0,
        top_speed: int = 500,
        cruising_speed: int = 350,
    ):
        super().__init__(
            unique_id,
            latitude,
            longitude,
            battery_percent,
            max_range,
            max_payload,
            current_payload,
        )
        self.top_speed = top_speed
        self.cruising_speed = cruising_speed

    def __str__(self):
        return (
            f"unique id = {self.unique_id}\n"
            f"latitude = {self.latitude}\n"
            f"longitude = {self.longitude}\n"
            f"battery remaining = {self.battery_percent}\n"
            f"max range = {self.max_range}\n"
            f"top speed = {self.top_speed}\n"
            f"cruising speed = {self.cruising_speed}"
        )

    def fly(self, distance: float) -> None:
        if distance > self.estimate_range():
            raise BatteryTooLowError(
                "Fixed wing drone flies only if battery percent is 100"
            )
        if distance < 0:
            raise ValueError("Cannot fly negative distance.")
        battery_used = (distance / self.max_range) * 100
        self.battery_percent -= battery_used
