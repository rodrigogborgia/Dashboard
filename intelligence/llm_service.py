import json
from datetime import datetime
from typing import Dict, Any

from openai import OpenAI
from config.settings import get_settings
from core.models import CalendarEvent, ContactContext, TacticalBriefing
from .prompts import get_negotiation_master_prompt
from utils.logger import get_logger

logger = get_logger(__name__)
settings = get_settings()

class LLMService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = "gpt-4o-mini"   # Cambia a gpt-4o si querés más potencia

    def generate_tactical_briefing(
        self,
        event: CalendarEvent,
        context: ContactContext
    ) -> TacticalBriefing:
        """Genera el Briefing Táctico usando el Prompt Maestro"""
        
        logger.info(f"🤖 Generando briefing para: {event.summary}")

        prompt = get_negotiation_master_prompt(event, context)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Eres un asistente experto en negociación táctica. Responde siempre en JSON válido."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,        # Bajo para mayor consistencia
                max_tokens=1200,
                response_format={"type": "json_object"}
            )

            raw_content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens if hasattr(response, 'usage') else None

            # Parsear JSON
            briefing_data: Dict[str, Any] = json.loads(raw_content)

                        # Parseo opcional para campos estructurados
            briefing = TacticalBriefing(
                event=event,
                contact=context,
                context_summary=context.summary,
                tactical_briefing=briefing_data,
                voss_empathy_tactics=briefing_data.get("voss_empathy_tactics"),
                isra_direct_copywriting=briefing_data.get("isra_direct_copywriting"),
                rain_framework=briefing_data.get("rain_framework"),
                confidence_score=0.88,
                tokens_used=tokens_used
            )

            # Construir objeto final
            briefing = TacticalBriefing(
                event=event,
                contact=context,
                context_summary=context.summary,
                tactical_briefing=briefing_data,
                confidence_score=0.88,   # Se puede mejorar con análisis posterior
                tokens_used=tokens_used
            )

            logger.info(f"✅ Briefing generado exitosamente (tokens: {tokens_used})")
            return briefing

        except json.JSONDecodeError as e:
            logger.error(f"❌ Error al parsear JSON del LLM: {e}")
            raise
        except Exception as e:
            logger.exception("Error en generación de briefing con LLM")
            raise