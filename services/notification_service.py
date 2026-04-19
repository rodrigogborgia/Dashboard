import json
from core.models import TacticalBriefing
from utils.logger import get_logger
import httpx

logger = get_logger(__name__)


class NotificationService:
    """Envío de notificaciones (Slack, WhatsApp, Push, etc.)"""

    def __init__(self):
        # Se puede expandir con Twilio, WhatsApp Business API, Firebase, etc.
        pass

    def send_briefing(self, briefing: TacticalBriefing, channel: str = "slack"):
        """Envía el briefing táctico por el canal elegido"""
        
        if channel == "slack":
            self._send_to_slack(briefing)
        elif channel == "console":
            self._print_to_console(briefing)
        else:
            logger.warning(f"Canal {channel} no implementado aún")

    def _send_to_slack(self, briefing: TacticalBriefing):
        """Envío a Slack vía webhook (simple y efectivo)"""
        # TODO: Implementar con settings.slack_webhook_url cuando lo agregues
        logger.info("📤 Enviando briefing a Slack (simulado)")

        # Formato bonito para Slack
        message = f"""
*🧠 Dashboard de Inteligencia Empática Pre-Reunión*

**Reunión:** {briefing.event.summary}
**Hora:** {briefing.event.start.strftime('%H:%M')} - {briefing.event.end.strftime('%H:%M')}
**Contacto:** {briefing.contact.contact_name or briefing.contact.contact_email}

**Apertura recomendada:**
> {briefing.tactical_briefing.get('recommended_opening', 'N/A')}

**Preguntas clave:**
{chr(10).join([f"• {q}" for q in briefing.tactical_briefing.get('questions_to_ask', [])[:4]])}

**Estrategia de cierre:** {briefing.tactical_briefing.get('closing_strategy', 'N/A')}
        """

        logger.info(f"📋 Mensaje Slack preparado:\n{message}")

        # Código real (descomentar cuando tengas el webhook):
        # if settings.slack_webhook_url:
        #     httpx.post(settings.slack_webhook_url, json={"text": message})

    def _print_to_console(self, briefing: TacticalBriefing):
        """Imprime bonito en consola (útil para desarrollo)"""
        print("\n" + "="*80)
        print("🧠 DASHBOARD DE INTELIGENCIA EMPÁTICA PRE-REUNIÓN")
        print("="*80)
        print(f"Reunión: {briefing.event.summary}")
        print(f"Hora: {briefing.event.start.strftime('%H:%M')} → {briefing.event.end.strftime('%H:%M')}")
        print(f"Contacto: {briefing.contact.contact_name} ({briefing.contact.contact_email})")
        print("\n📌 APERTURA RECOMENDADA:")
        print(briefing.tactical_briefing.get("recommended_opening", "N/A"))
        print("\n❓ PREGUNTAS CLAVE:")
        for q in briefing.tactical_briefing.get("questions_to_ask", [])[:5]:
            print(f"   • {q}")
        print("\n🎯 ESTRATEGIA DE CIERRE:")
        print(briefing.tactical_briefing.get("closing_strategy", "N/A"))
        print("="*80 + "\n")