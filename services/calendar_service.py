import datetime
from typing import List, Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from config.settings import get_settings
from core.models import CalendarEvent, Attendee
from utils.logger import get_logger

logger = get_logger(__name__)
settings = get_settings()

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


class CalendarService:
    def __init__(self):
        self.creds: Optional[Credentials] = None
        self._authenticate()

    def _authenticate(self):
        """Autenticación OAuth2 con persistencia de token"""
        token_path = settings.google_token_full_path

        if token_path.exists():
            self.creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                logger.info("🔄 Renovando token de Google Calendar...")
                self.creds.refresh(Request())
            else:
                logger.info("🔑 Iniciando flujo de autenticación OAuth2...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(settings.google_credentials_full_path), SCOPES
                )
                self.creds = flow.run_local_server(port=0)

            # Guardar token
            with open(token_path, "w") as token:
                token.write(self.creds.to_json())
            logger.info(f"✅ Token guardado en: {token_path}")

    def list_upcoming_events(
        self,
        time_min: datetime.datetime,
        time_max: Optional[datetime.datetime] = None,
        max_results: int = 10,
        calendar_id: str = "primary"
    ) -> List[CalendarEvent]:
        """Obtiene eventos en la ventana de tiempo indicada"""
        try:
            service = build("calendar", "v3", credentials=self.creds)

            events_result = service.events().list(
                calendarId=calendar_id,
                timeMin=time_min.isoformat() + "Z",
                timeMax=time_max.isoformat() + "Z" if time_max else None,
                maxResults=max_results,
                singleEvents=True,
                orderBy="startTime",
            ).execute()

            events = events_result.get("items", [])

            parsed_events: List[CalendarEvent] = []
            for event in events:
                start_str = event["start"].get("dateTime") or event["start"].get("date")
                end_str = event["end"].get("dateTime") or event["end"].get("date")

                start = datetime.datetime.fromisoformat(start_str.replace("Z", "+00:00"))
                end = datetime.datetime.fromisoformat(end_str.replace("Z", "+00:00"))

                attendees = [
                    Attendee(
                        email=att.get("email", ""),
                        name=att.get("displayName"),
                        response_status=att.get("responseStatus")
                    )
                    for att in event.get("attendees", [])
                ]

                parsed_events.append(
                    CalendarEvent(
                        event_id=event["id"],
                        summary=event.get("summary", "Sin título"),
                        start=start,
                        end=end,
                        attendees=attendees,
                        description=event.get("description"),
                        location=event.get("location"),
                        html_link=event.get("htmlLink")
                    )
                )

            return parsed_events

        except HttpError as error:
            logger.error(f"❌ Error HTTP en Calendar API: {error}")
            raise
        except Exception as e:
            logger.exception("Error inesperado en CalendarService")
            raise