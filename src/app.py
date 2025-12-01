import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + "/..")
from datetime import date

try:
    import boto3
except ImportError:
    print("Error: boto3 is not installed. Please install it using 'pip install boto3'")
    sys.exit(1)

from src.domain.user import User, UserRole
from src.domain.caravan import Caravan, CaravanStatus
from src.data_access.dynamodb_repository import DynamoDBReservationRepository
from src.application.reservation_service import ReservationService
from src.common.custom_exceptions import ReservationConflictException

def main():
    """
    Main function to demonstrate the reservation system.
    """
    # 1. Init Repository and Service
    try:
        reservation_repo = DynamoDBReservationRepository()
        reservation_service = ReservationService(reservation_repo)
    except Exception as e:
        print(f"Error initializing DynamoDB repository: {e}")
        print("Please ensure your AWS credentials and region are configured correctly.")
        sys.exit(1)


    # 2. Create dummy User and Caravan data
    host_user = User(user_id="host_01", name="John Doe", contact="john.d@example.com", role=UserRole.HOST, trust_score=95)
    guest_user = User(user_id="guest_01", name="Jane Smith", contact="jane.s@example.com", role=UserRole.GUEST, trust_score=88)
    caravan = Caravan(caravan_id="caravan_01", host_id=host_user.user_id, location="Mountain View", capacity=4, daily_rate=150.0, status=CaravanStatus.AVAILABLE)

    print("--- Caravan Reservation System Demo ---")

    # --- Scenario 1: Successful Reservation ---
    print("\n[Scenario 1] Attempting a new reservation...")
    try:
        start_date_1 = date(2025, 7, 10)
        end_date_1 = date(2025, 7, 15)
        # 3. Call the service to create a reservation
        reservation1 = reservation_service.create_reservation(
            guest_id=guest_user.user_id,
            caravan_id=caravan.caravan_id,
            start_date=start_date_1,
            end_date=end_date_1,
            total_price=(end_date_1 - start_date_1).days * caravan.daily_rate
        )
        # 4. Print success
        print(f"  [SUCCESS] Reservation created successfully!")
        print(f"    ID: {reservation1.reservation_id}, Duration: {reservation1.start_date} to {reservation1.end_date}\n")
    except (ValueError, ReservationConflictException, boto3.exceptions.Boto3Error) as e:
        # 4. Print fail
        print(f"  [FAIL] Could not create reservation. Reason: {e}\n")


    # --- Scenario 2: Conflicting Reservation ---
    print("[Scenario 2] Attempting a conflicting reservation...")
    try:
        start_date_2 = date(2025, 7, 14) # This overlaps with the first reservation
        end_date_2 = date(2025, 7, 20)
        # 3. Call the service again
        reservation2 = reservation_service.create_reservation(
            guest_id=guest_user.user_id,
            caravan_id=caravan.caravan_id,
            start_date=start_date_2,
            end_date=end_date_2,
            total_price=(end_date_2 - start_date_2).days * caravan.daily_rate
        )
        # 4. Print success (This shouldn't be reached)
        print(f"  [SUCCESS] Reservation created successfully! ID: {reservation2.reservation_id}\n")
    except (ValueError, ReservationConflictException, boto3.exceptions.Boto3Error) as e:
        # 4. Print fail
        print(f"  [FAIL] Could not create reservation as expected.")
        print(f"    Reason: {e}\n")


    # --- Scenario 3: Invalid Date Range ---
    print("[Scenario 3] Attempting a reservation with invalid dates...")
    try:
        start_date_3 = date(2025, 8, 10)
        end_date_3 = date(2025, 8, 9) # End date is before start date
        # 3. Call the service
        reservation3 = reservation_service.create_reservation(
            guest_id=guest_user.user_id,
            caravan_id=caravan.caravan_id,
            start_date=start_date_3,
            end_date=end_date_3,
            total_price=0
        )
        # 4. Print success (This shouldn't be reached)
        print(f"  [SUCCESS] Reservation created successfully! ID: {reservation3.reservation_id}\n")
    except (ValueError, ReservationConflictException, boto3.exceptions.Boto3Error) as e:
        # 4. Print fail
        print(f"  [FAIL] Could not create reservation as expected.")
        print(f"    Reason: {e}\n")


if __name__ == "__main__":
    main()