from enum import Enum
from datetime import date, timedelta

class ReservationStatus(Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"

class Reservation:
    def __init__(self, reservation_id: str, guest_id: str, caravan_id: str, start_date: date, end_date: date, total_price: float, status: ReservationStatus):
        self.reservation_id = reservation_id
        self.guest_id = guest_id
        self.caravan_id = caravan_id
        self.start_date = start_date
        self.end_date = end_date
        self.total_price = total_price
        self.status = status

    @property
    def duration(self) -> timedelta:
        return self.end_date - self.start_date