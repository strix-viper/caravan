from typing import Dict, Optional, List
from src.domain.reservation import Reservation

class ReservationRepository:
    def __init__(self):
        self._reservations: Dict[str, Reservation] = {}

    def save(self, reservation: Reservation):
        self._reservations[reservation.reservation_id] = reservation

    def find_by_id(self, reservation_id: str) -> Optional[Reservation]:
        return self._reservations.get(reservation_id)

    def find_by_caravan_id(self, caravan_id: str) -> List[Reservation]:
        return [res for res in self._reservations.values() if res.caravan_id == caravan_id]
