from datetime import datetime, timedelta
from typing import List, Dict

from config.settings import get_settings
from services.calendar_service import CalendarService
from services.crm_service import CRMService
from intelligence.llm_service import LLMService
from services.notification_service import NotificationService
from core.models import TacticalBriefing, CalendarEvent
from utils.logger import get_logger

logger = get_logger(__name__)
settings = get_settings()


class BriefingOrchestrator:
    def __init__(self):
        self.calendar_service = CalendarService()
        self.crm_service = CRMService()
        self.llm_service = LLMService()
        self.notification_service = NotificationService()

    def _is_real_meeting(self, event: CalendarEvent) -> bool:
        """Determina si es una reunión real con contacto (tiene al menos un attendee con email)"""
        return any("@" in att.email for att in event.attendees)

    def process_full_day(self, target_date: datetime | None = None) -> Dict:
        """
        Escanea TODO un día completo (por defecto = día siguiente).
        Devuelve un reporte consolidado.
        """
        if target_date is None:
            target_date = datetime.utcnow() + timedelta(days=1)

        # Ventana: 00:00 a 23:59 del día objetivo
        start_of_day = datetime(target_date.year, target_date.month, target_date.day, 0, 0, 0)
        end_of_day = start_of_day + timedelta(days=1)

        logger.info(f"🔄 Escaneando día completo: {start_of_day.strftime('%Y-%m-%d')}")

        events = self.calendar_service.list_upcoming_events(
            time_min=start_of_day,
            time_max=end_of_day,
            max_results=50
        )

        full_briefings: List[TacticalBriefing] = []
        placeholders: List[Dict] = []

        for event in events:
            if self._is_real_meeting(event):
                try:
                    # Tomamos el primer attendee con email
                    main_attendee = next(att for att in event.attendees if "@" in att.email)
                    context = self.crm_service.get_last_interactions(main_attendee.email)

                    briefing = self.llm_service.generate_tactical_briefing(event, context)
                    full_briefings.append(briefing)

                    self.notification_service.send_briefing(briefing, channel="console")
                    logger.info(f"✅ Briefing completo generado: {event.summary}")
                except Exception as e:
                    logger.exception(f"Error procesando reunión real: {event.summary}")
            else:
                # Placeholder
                placeholders.append({
                    "start": event.start.strftime("%H:%M"),
                    "end": event.end.strftime("%H:%M"),
                    "summary": event.summary,
                    "type": "placeholder"
                })
                logger.info(f"📌 Placeholder detectado: {event.summary} ({event.start.strftime('%H:%M')})")

        # Reporte consolidado
        report = {
            "date": start_of_day.strftime("%Y-%m-%d"),
            "total_events": len(events),
            "real_meetings": len(full_briefings),
            "placeholders": len(placeholders),
            "briefings": [b.model_dump() for b in full_briefings],
            "placeholders_list": placeholders
        }

        logger.info(f"🎯 Día escaneado. {len(full_briefings)} reuniones reales + {len(placeholders)} placeholders.")
        return report


# Para mantener compatibilidad con el código anterior
    def process_upcoming_meetings(self, minutes_ahead: int = 40):
        """Versión legacy (la que usábamos antes)"""
        # Por ahora la dejamos, pero en el futuro la podemos deprecar
        pass