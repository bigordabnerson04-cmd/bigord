from typing import Dict, List, Optional

from domain.entities.reservation import Reservation
from application.interfaces.repositories import ReservationRepository


class InMemoryReservationRepository(ReservationRepository):
    def __init__(self):
        self._reservations: Dict[int, Reservation] = {}
        self._id_counter: int = 0

    def add(self, reservation: Reservation) -> Reservation:
        self._reservations[reservation.id] = reservation
        return reservation

    def get_by_id(self, reservation_id: int) -> Optional[Reservation]:
        return self._reservations.get(reservation_id)

    def list_all(self) -> List[Reservation]:
        return list(self._reservations.values())

    def list_by_room(self, room_id: int) -> List[Reservation]:
        return [r for r in self._reservations.values() if r.room_id == room_id]

    def next_id(self) -> int:
        self._id_counter += 1
        return self._id_counter
