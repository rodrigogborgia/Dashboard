from typing import List
from core.models import ContactContext
from utils.logger import get_logger

logger = get_logger(__name__)


class CRMService:
    """Servicio para obtener contexto de contactos desde HubSpot, Gmail, etc."""

    def __init__(self):
        # Aquí irán las credenciales de HubSpot, Gmail API, etc.
        pass

    def get_last_interactions(self, contact_email: str, limit: int = 3) -> ContactContext:
        """
        Placeholder - Devuelve contexto simulado.
        En el futuro integrará:
         - HubSpot API (deals, engagements, notes)
         - Gmail API (últimos emails)
         - Calendar histórico
        """
        logger.info(f"📇 Buscando últimas interacciones con {contact_email}")

        # === SIMULACIÓN POR AHORA ===
        simulated_context = ContactContext(
            contact_email=contact_email,
            contact_name="María López",           # Extraer del attendee
            company="Acme Solutions",
            last_interactions=[
                {"type": "email", "date": "2026-04-12", "summary": "Interés en pricing premium"},
                {"type": "call", "date": "2026-04-08", "summary": "Objeción sobre soporte técnico"},
                {"type": "meeting", "date": "2026-03-25", "summary": "Acuerdo verbal en volumen"}
            ],
            summary=(
                "El contacto mostró interés en la propuesta premium el 12/04. "
                "Expresó preocupación por el soporte post-venta el 08/04. "
                "En la última reunión hubo acuerdo verbal sobre volumen mínimo."
            )
        )

        return simulated_context