from enum import Enum

class CaravanStatus(Enum):
    AVAILABLE = "AVAILABLE"
    RESERVED = "RESERVED"

class Caravan:
    def __init__(self, caravan_id: str, host_id: str, location: str, capacity: int, daily_rate: float, status: CaravanStatus):
        self.caravan_id = caravan_id
        self.host_id = host_id
        self.location = location
        self.capacity = capacity
        self.daily_rate = daily_rate
        self.status = status
