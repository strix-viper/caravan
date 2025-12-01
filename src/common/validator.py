from datetime import date
from typing import List
from src.domain.reservation import Reservation
from src.common.custom_exceptions import ReservationConflictException

class ReservationValidator:
    def validate_duration(self, start_date: date, end_date: date):
        if not isinstance(start_date, date) or not isinstance(end_date, date):
            raise TypeError("start_date and end_date must be datetime.date objects.")
        if start_date >= end_date:
            raise ValueError("Start date must be before end date.")

    def validate_no_overlap(self, start_date: date, end_date: date, existing_reservations: List[Reservation]):
        self.validate_duration(start_date, end_date) # Ensure basic duration validity

        for existing_res in existing_reservations:
            # Check for overlap:
            # An overlap occurs if the new reservation's period starts before the existing one ends,
            # AND the new reservation's period ends after the existing one starts.
            # No overlap if: new_end <= existing_start OR new_start >= existing_end
            # So, overlap if: NOT (new_end <= existing_start OR new_start >= existing_end)
            # Which simplifies to: new_end > existing_start AND new_start < existing_end
            if not (end_date <= existing_res.start_date or start_date >= existing_res.end_date):
                raise ReservationConflictException(
                    f"Reservation from {start_date} to {end_date} conflicts with existing reservation "
                    f"from {existing_res.start_date} to {existing_res.end_date} (ID: {existing_res.reservation_id})."
                )
