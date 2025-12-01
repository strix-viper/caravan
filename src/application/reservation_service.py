from datetime import date
from src.domain.reservation import Reservation, ReservationStatus
from src.data_access.dynamodb_repository import DynamoDBReservationRepository
from src.common.custom_exceptions import ReservationConflictException
import uuid

class ReservationService:
    def __init__(self, reservation_repo: DynamoDBReservationRepository):
        self.reservation_repo = reservation_repo

    def create_reservation(self, guest_id: str, caravan_id: str, start_date: date, end_date: date, total_price: float) -> Reservation:
        if start_date >= end_date:
            raise ValueError("Start date must be before end date.")

        existing_reservations = self.reservation_repo.find_by_caravan_id(caravan_id)
        for existing in existing_reservations:
            if not (end_date < existing.start_date or start_date > existing.end_date):
                raise ReservationConflictException("Reservation dates conflict with an existing reservation.")

        new_reservation = Reservation(
            reservation_id=str(uuid.uuid4()),
            guest_id=guest_id,
            caravan_id=caravan_id,
            start_date=start_date,
            end_date=end_date,
            total_price=total_price,
            status=ReservationStatus.PENDING
        )

        self.reservation_repo.save(new_reservation)
        return new_reservation
