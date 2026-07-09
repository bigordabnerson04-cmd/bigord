"""
Exceptions du domaine.
Elles représentent des violations de règles métier, indépendamment
de toute technologie (pas de HTTP, pas de CLI, etc.).
"""


class DomainError(Exception):
    """Exception de base pour toutes les erreurs métier."""
    pass


class InvalidReservationPeriodError(DomainError):
    """La date de fin est antérieure ou égale à la date de début."""
    pass


class RoomNotFoundError(DomainError):
    """La chambre demandée n'existe pas."""
    pass


class ReservationNotFoundError(DomainError):
    """La réservation demandée n'existe pas."""
    pass


class RoomNotAvailableError(DomainError):
    """La chambre est déjà réservée sur la période demandée."""
    pass


class ReservationAlreadyCancelledError(DomainError):
    """La réservation a déjà été annulée."""
    pass
