# Create custom dataclasses for mission.
from dataclasses import dataclass


@dataclass
class Mission:
    mission_id: str
    source_latitude: float
    source_longitude: float
    destination_latitude: float
    destination_longitude: float
    payload: float
    express: bool


@dataclass
class MissionRequest:
    payload: float
    source_latitude: float
    source_longitude: float
    destination_latitude: float
    destination_longitude: float
    express: bool
