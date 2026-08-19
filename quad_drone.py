from drone import Drone
from exceptions import OutOfRangeError


# sub class quad drone, inherits from parent Drone class.
class QuadDrone(Drone):
    def __init__(
        self,
        unique_id: str,
        latitude: float,
        longitude: float,
        battery_percent: float = 100,
        max_range: int = 150,
        max_payload: int = 25,
        current_payload: float = 0,
        speed: int = 60,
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
        self.speed = speed

    def __str__(self):
        return (
            f"unique id = {self.unique_id}\n"
            f"latitude = {self.latitude}\n"
            f"longitude = {self.longitude}\n"
            f"battery percent = {self.battery_percent}\n"
            f"max range = {self.max_range}\n"
            f"speed = {self.speed}"
        )

    def fly(self, distance: float) -> None:
        if distance > self.estimate_range():
            raise OutOfRangeError("Destination is out of range")
        if distance < 0:
            raise ValueError("Cannot fly negative distance.")
        battery_used = (distance / self.max_range) * 100
        self.battery_percent -= battery_used

    def needs_recharge(self) -> bool:
        if self.battery_percent < 20:
            return True
        else:
            return False
