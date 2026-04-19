from datetime import datetime
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class Attendee(BaseModel):
    email: str
    name: Optional[str] = None
    response_status: Optional[str] = None


class CalendarEvent(BaseModel):
    event_id: str
    summary: str
    start: datetime
    end: datetime
    attendees: List[Attendee] = Field(default_factory=list)
    description: Optional[str] = None
    location: Optional[str] = None
    html_link: Optional[str] = None


class ContactContext(BaseModel):
    contact_email: str
    contact_name: Optional[str] = None
    company: Optional[str] = None
    last_interactions: List[Dict[str, Any]] = Field(default_factory=list)
    summary: str = ""


class TacticalBriefing(BaseModel):
    """Modelo final del Briefing Táctico generado por la IA"""
    briefing_id: str = Field(default_factory=lambda: f"briefing_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}")
    generated_at: datetime = Field(default_factory=datetime.utcnow)

    event: CalendarEvent
    contact: ContactContext

    context_summary: str
    tactical_briefing: Dict[str, Any]   # Contendrá secciones de Voss + Isra Bravo

    confidence_score: float = Field(default=0.85, ge=0.0, le=1.0)
    tokens_used: Optional[int] = None

    voss_empathy_tactics: Optional[List[str]] = None
    isra_direct_copywriting: Optional[List[str]] = None
    rain_framework: Optional[Dict[str, str]] = None
