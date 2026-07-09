from datetime import date

from domain.entities.reservation import Reservation
from domain.exceptions import RoomNotFoundError, RoomNotAvailableError
from application.interfaces.repositories import RoomRepository, ReservationRepository
from application.use_cases.check_availability import CheckAvailabilityUseCase


class CreateReservationUseCase:
    """
    Cas d'usage : créer une réservation pour une chambre.

    Orchestre : vérification de l'existence de la chambre, vérification
    de la disponibilité, puis création et sauvegarde de la réservation.
    """

    def __init__(
        self,
        room_repository: RoomRepository,
        reservation_repository: ReservationRepository,
    ):
        self._room_repository = room_repository
        self._reservation_repository = reservation_repository
        self._check_availability = CheckAvailabilityUseCase(
            room_repository, reservation_repository
        )

    def execute(
        self, room_id: int, guest_name: str, start_date: date, end_date: date
    ) -> Reservation:
        room = self._room_repository.get_by_id(room_id)
        if room is None:
            raise RoomNotFoundError(f"Chambre #{room_id} introuvable.")

        is_available = self._check_availability.execute(room_id, start_date, end_date)
        if not is_available:
            raise RoomNotAvailableError(
                f"La chambre #{room_id} n'est pas disponible du "
                f"{start_date} au {end_date}."
            )

        reservation = Reservation(
            id=self._reservation_repository.next_id(),
            room_id=room_id,
            guest_name=guest_name,
            start_date=start_date,
            end_date=end_date,
        )
        return self._reservation_repository.add(reservation)
