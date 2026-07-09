from typing import List, Optional

from domain.entities.reservation import Reservation
from application.interfaces.repositories import ReservationRepository


class ListReservationsUseCase:
    """Cas d'usage : lister les réservations, avec filtre optionnel par chambre."""

    def __init__(self, reservation_repository: ReservationRepository):
        self._reservation_repository = reservation_repository

    def execute(self, room_id: Optional[int] = None) -> List[Reservation]:
        if room_id is not None:
            return self._reservation_repository.list_by_room(room_id)
        return self._reservation_repository.list_all()
