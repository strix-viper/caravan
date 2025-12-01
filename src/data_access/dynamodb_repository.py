import os
import boto3
from datetime import date
from decimal import Decimal
from src.domain.reservation import Reservation, ReservationStatus

class DynamoDBReservationRepository:
    def __init__(self):
        self.dynamodb = boto3.resource(
            'dynamodb',
            region_name=os.environ.get('AWS_REGION', 'us-east-1')
        )
        self.table = self.dynamodb.Table('CaravanReservations')

    def _to_item(self, reservation: Reservation):
        return {
            'reservation_id': reservation.reservation_id,
            'guest_id': reservation.guest_id,
            'caravan_id': reservation.caravan_id,
            'start_date': reservation.start_date.isoformat(),
            'end_date': reservation.end_date.isoformat(),
            'total_price': Decimal(str(reservation.total_price)),
            'status': reservation.status.value
        }

    def _from_item(self, item: dict) -> Reservation:
        return Reservation(
            reservation_id=item['reservation_id'],
            guest_id=item['guest_id'],
            caravan_id=item['caravan_id'],
            start_date=date.fromisoformat(item['start_date']),
            end_date=date.fromisoformat(item['end_date']),
            total_price=float(item['total_price']),
            status=ReservationStatus(item['status'])
        )

    def save(self, reservation: Reservation):
        item = self._to_item(reservation)
        self.table.put_item(Item=item)

    def find_by_id(self, reservation_id: str) -> Reservation | None:
        response = self.table.get_item(Key={'reservation_id': reservation_id})
        item = response.get('Item')
        if item:
            return self._from_item(item)
        return None

    def find_by_caravan_id(self, caravan_id: str) -> list[Reservation]:
        response = self.table.query(
            IndexName='CaravanIndex',
            KeyConditionExpression=boto3.dynamodb.conditions.Key('caravan_id').eq(caravan_id)
        )
        items = response.get('Items', [])
        return [self._from_item(item) for item in items]
