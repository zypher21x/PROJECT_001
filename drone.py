# Parent drone class
from exceptions import PayloadTooHeavyError


class Drone:
    def __init__(
        self,
        unique_id,
        latitude,
        longitude,
        battery_percent,
        max_range,
        max_payload,
        current_payload,
    ):
        self.unique_id = unique_id
        self.latitude = latitude
        self.longitude = longitude
        self.battery_percent = battery_percent
        self.max_range = max_range
        self.max_payload = max_payload
        self.current_payload = current_payload

    def load(self, weight: float) -> None:
        if (self.current_payload + weight) > self.max_payload:
            raise PayloadTooHeavyError
        if weight < 0:
            raise ValueError("Cannot load negative weight.")
        self.current_payload += weight

    def unload(self, weight: float) -> None:
        if weight > self.current_payload:
            raise ValueError("Weight exceeds payload")
        if weight < 0:
            raise ValueError("Please check weight. Cannot unload negative weight.")
        self.current_payload -= weight

    def estimate_range(self) -> float:
        return (self.battery_percent / 100) * self.max_range

    def update_position(self, latitude: float, longitude: float) -> None:
        self.latitude = latitude
        self.longitude = longitude

    def recharge(self) -> None:
        self.battery_percent = 100

    def is_available(self) -> bool:
        if self.battery_percent == 100 and self.current_payload == 0:
            return True
        else:
            return False
