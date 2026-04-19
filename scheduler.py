import schedule
import time
from datetime import datetime
from services.briefing_orchestrator import BriefingOrchestrator
from utils.logger import get_logger

logger = get_logger(__name__)


def run_nightly_preparation():
    """Job nocturno: prepara TODO el día siguiente a las 20:00"""
    logger.info("🌙 Iniciando preparación nocturna del día siguiente...")
    orchestrator = BriefingOrchestrator()
    report = orchestrator.process_full_day()
    
    # Opcional: aquí podríamos guardar el reporte en JSON o enviarlo por Slack
    logger.info(f"✅ Preparación nocturna finalizada para el día {report['date']}")


def main_scheduler():
    logger.info("⏰ Scheduler del Dashboard de Inteligencia Empática Pre-Reunión iniciado")
    logger.info("Job nocturno configurado a las 20:00 hs (hora local del servidor)")

    # Job nocturno diario a las 20:00
    schedule.every().day.at("20:00").do(run_nightly_preparation)

    # Primera ejecución inmediata (para pruebas)
    run_nightly_preparation()

    while True:
        schedule.run_pending()
        time.sleep(30)  # Revisar cada 30 segundos


if __name__ == "__main__":
    main_scheduler()