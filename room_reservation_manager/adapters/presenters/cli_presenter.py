"""
Presenter (Adapter).

Transforme les résultats retournés par le contrôleur en texte affichable
dans la console. Si demain on ajoute une interface web, on écrirait un
autre présentateur (ex: JsonPresenter) sans toucher au controller ni
aux use cases.
"""
from typing import Any, Dict


class CliPresenter:
    @staticmethod
    def present(result: Dict[str, Any]) -> str:
        if not result["success"]:
            return f"❌ Erreur : {result['error']}"

        data = result["data"]

        if isinstance(data, list):
            if not data:
                return "(aucun résultat)"
            return "\n".join(f"- {item}" for item in data)

        if isinstance(data, bool):
            return "✅ Disponible" if data else "🚫 Non disponible"

        return f"✅ {data}"
