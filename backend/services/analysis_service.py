import logging
import time
import json
from typing import List, Dict

from agents.grammar_agent import agent_os_grammar
from agents.logical_agent import agent_os_logical
from agents.rigor_agent import agent_os_rigor
from core.connection import get_db
from models.analysis_model import AnalysisRequest, AnalysisResponse

logger = logging.getLogger(__name__)


class AnalysisService:
    def __init__(self):
        self.agents = {
            "grammar_correction": agent_os_grammar,
            "logical_flow": agent_os_logical,
            "methodological_rigor": agent_os_rigor
        }

    async def analyze_text(self, request: AnalysisRequest) -> AnalysisResponse:
        start_time = time.monotonic()
        logger.info(f"Analisando texto para seção: {request.section}")

        context = {
            "section": request.section,
            "title_tcc": request.title,
            "area_knowledge": request.area,
            "model_rigor": request.rigor
        }

        all_corrections: List[Dict] = []

        # 🔴 CORREÇÃO REAL DO BUG
        for agent_name in request.agents:
            agent = self.agents.get(agent_name)
            if not agent:
                logger.warning(f"Agente ignorado (não encontrado): {agent_name}")
                continue

            result = await agent.analyze(request.text, context)
            correction = result.get("corrections")

            if correction:
                all_corrections.append(correction)

        end_time = time.monotonic()
        duration = end_time - start_time

        connection = get_db()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                INSERT INTO corrections
                    (user_id, title, section, correction, analysis_time)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    request.user_id,
                    request.title,
                    request.section,
                    json.dumps(all_corrections, ensure_ascii=False),
                    duration
                )
            )
            connection.commit()
            logger.info("Correção salva com sucesso no banco")

        except Exception as e:
            logger.error(f"Erro ao salvar correção no banco: {e}")

        finally:
            cursor.close()
            connection.close()

        return AnalysisResponse(
            analysis_id=f"analysis_{int(time.time())}",
            original_text=request.text[:100] + "..." if len(request.text) > 100 else request.text,
            section=request.section,
            correction=all_corrections
        )


# 🔴 ISTO PRECISA EXISTIR (era o erro do import)
analysis_service = AnalysisService()

