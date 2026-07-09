from domain.entities.reservation import Reservation
from domain.exceptions import ReservationNotFoundError
from application.interfaces.repositories import ReservationRepository


class CancelReservationUseCase:
    """Cas d'usage : annuler une réservation existante."""

    def __init__(self, reservation_repository: ReservationRepository):
        self._reservation_repository = reservation_repository

    def execute(self, reservation_id: int) -> Reservation:
        reservation = self._reservation_repository.get_by_id(reservation_id)
        if reservation is None:
            raise ReservationNotFoundError(
                f"Réservation #{reservation_id} introuvable."
            )
        reservation.cancel()  # la règle métier vit dans l'entité elle-même
        return reservation
