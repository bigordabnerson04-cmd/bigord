"""
Entité Room (Chambre).

Une Entity, au sens Clean Architecture, encapsule les règles métier
les plus générales et les plus stables de l'application. Elle ne connaît
rien de la base de données, du CLI ou d'un quelconque framework.
"""
from dataclasses import dataclass


@dataclass
class Room:
    id: int
    name: str
    capacity: int
    room_type: str = "standard"  # ex: standard, suite, dortoir...
    price_per_night: float = 0.0

    def __post_init__(self):
        if self.capacity <= 0:
            raise ValueError("La capacité d'une chambre doit être positive.")
        if self.price_per_night < 0:
            raise ValueError("Le prix par nuit ne peut pas être négatif.")

    def __str__(self) -> str:
        return (
            f"Chambre #{self.id} - {self.name} "
            f"({self.room_type}, capacité: {self.capacity}, "
            f"{self.price_per_night:.2f}€/nuit)"
        )
