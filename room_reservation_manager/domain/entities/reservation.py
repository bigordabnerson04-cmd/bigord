"""
Entité Reservation (Réservation).

Contient la règle métier centrale du projet : deux réservations actives
pour la même chambre ne peuvent pas se chevaucher dans le temps.
"""
from dataclasses import dataclass
from datetime import date
from enum import Enum

from domain.exceptions import (
    InvalidReservationPeriodError,
    ReservationAlreadyCancelledError,
)


class ReservationStatus(Enum):
    CONFIRMED = "confirmée"
    CANCELLED = "annulée"


@dataclass
class Reservation:
    id: int
    room_id: int
    guest_name: str
    start_date: date
    end_date: date
    status: ReservationStatus = ReservationStatus.CONFIRMED

    def __post_init__(self):
        if self.start_date >= self.end_date:
            raise InvalidReservationPeriodError(
                "La date de départ doit être après la date d'arrivée."
            )

    def overlaps_with(self, start_date: date, end_date: date) -> bool:
        """
        Règle métier : deux périodes se chevauchent si l'une commence
        avant que l'autre ne se termine (bornes de type [start, end[).
        Une réservation annulée ne bloque jamais une nouvelle réservation.
        """
        if self.status == ReservationStatus.CANCELLED:
            return False
        return self.start_date < end_date and start_date < self.end_date

    def cancel(self) -> None:
        if self.status == ReservationStatus.CANCELLED:
            raise ReservationAlreadyCancelledError(
                f"La réservation #{self.id} est déjà annulée."
            )
        self.status = ReservationStatus.CANCELLED

    def nights(self) -> int:
        return (self.end_date - self.start_date).days

    def __str__(self) -> str:
        return (
            f"Réservation #{self.id} - Chambre {self.room_id} - "
            f"{self.guest_name} - du {self.start_date} au {self.end_date} "
            f"({self.nights()} nuit(s)) - {self.status.value}"
        )
