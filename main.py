import sys
from pathlib import Path

# Forzar path correcto
project_root = str(Path(__file__).parent.resolve())
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from services.briefing_orchestrator import BriefingOrchestrator
from utils.logger import get_logger

logger = get_logger(__name__)


def main():
    logger.info("🚀 Ejecución a demanda - Escaneando día completo...")
    
    orchestrator = BriefingOrchestrator()
    report = orchestrator.process_full_day()   # ← Día siguiente completo
    
    logger.info("✅ Escaneo a demanda finalizado.")


if __name__ == "__main__":
    main()