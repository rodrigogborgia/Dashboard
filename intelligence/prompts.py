from core.models import CalendarEvent, ContactContext


def get_negotiation_master_prompt(event: CalendarEvent, context: ContactContext) -> str:
    """Prompt Maestro de Negociación - Integrando empatía táctica, copywriting directo e inspiración RAIN"""
    
    prompt = f"""
Eres un experto en preparación de reuniones de ventas y negociación de alto nivel.
Tu rol es generar un briefing profesional, práctico y accionable de 15 minutos antes de la reunión.

**Evento:**
- Título: {event.summary}
- Hora: {event.start.strftime('%H:%M')} - {event.end.strftime('%H:%M')}
- Descripción: {event.description or 'Sin descripción'}

**Contacto:**
- Nombre: {context.contact_name or 'Desconocido'}
- Email: {context.contact_email}
- Empresa: {context.company or 'No especificada'}

**Contexto de interacciones previas:**
{context.summary if context.summary else 'No hay interacciones previas registradas.'}

---

**Enfoque integrado que debes aplicar (resumen de tres ideas probadas):**

1. **Empatía táctica** (inspirada en técnicas de negociación de alto impacto):
   - Labeling (nombrar emociones), Mirroring (reflejar), preguntas calibradas (“¿Cómo…?”, “¿Qué pasaría si…?”), “no” orientado.

2. **Copywriting directo** (estilo Isra Bravo):
   - Lenguaje claro, preguntas de alto valor, future pacing (visualizar el futuro deseado), cierres emocionales y directos.

3. **Estructura de conversación inspirada en RAIN**:
   - Rapport → Aspirations & Afflictions (descubrir aspiraciones positivas y dolores reales)
   - Impact (cuantificar consecuencias y valor)
   - New Reality (pintar la nueva realidad deseada con antes/después)

**Instrucciones para el briefing:**

Genera un briefing extremadamente práctico y accionable. 
Estructura tu respuesta **exactamente** en este formato JSON (sin markdown ni texto extra):

{{
  "voss_empathy_tactics": ["3-5 tácticas concretas de empatía táctica adaptadas al contexto"],
  "isra_direct_copywriting": ["3-4 elementos de copywriting directo y preguntas de alto valor"],
  "rain_framework": [
    "Rapport: cómo construir conexión inicial",
    "Aspirations & Afflictions: qué preguntar para descubrir aspiraciones y dolores",
    "Impact: cómo cuantificar valor y urgencia",
    "New Reality: cómo pintar la nueva realidad deseada"
  ],
  "key_objectives": ["2-4 objetivos claros y medibles para esta reunión"],
  "potential_objections": ["posibles objeciones basadas en el contexto"],
  "recommended_opening": "Frase exacta sugerida para abrir la reunión (máximo 2 líneas, tono profesional)",
  "questions_to_ask": ["4-6 preguntas poderosas ordenadas por prioridad (mezclando los tres enfoques)"],
  "red_flags": ["señales de alerta a detectar"],
  "closing_strategy": "Estrategia de cierre recomendada (incluyendo future pacing y cierre directo)"
}}

Reglas importantes:
- Todo debe ser profesional, claro y listo para usar en un entorno corporativo.
- Adapta cada táctica al contexto específico del contacto y las interacciones previas.
- Sé concreto, accionable y sin relleno teórico.
- Prioriza Inteligencia Empática: entender emociones y aspiraciones antes de empujar soluciones.
- Mantén el tono ejecutivo y colaborativo.

Devuelve **únicamente** el JSON válido.
"""
    return prompt.strip()