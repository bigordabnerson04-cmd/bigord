from datetime import date

from domain.exceptions import RoomNotFoundError
from application.interfaces.repositories import RoomRepository, ReservationRepository


class CheckAvailabilityUseCase:
    """Cas d'usage : vérifier si une chambre est libre sur une période donnée."""

    def __init__(
        self,
        room_repository: RoomRepository,
        reservation_repository: ReservationRepository,
    ):
        self._room_repository = room_repository
        self._reservation_repository = reservation_repository

    def execute(self, room_id: int, start_date: date, end_date: date) -> bool:
        room = self._room_repository.get_by_id(room_id)
        if room is None:
            raise RoomNotFoundError(f"Chambre #{room_id} introuvable.")

        existing_reservations = self._reservation_repository.list_by_room(room_id)
        for reservation in existing_reservations:
            if reservation.overlaps_with(start_date, end_date):
                return False
        return True
