from typing import List
from app.ingestion.providers.base import Provider
from app.core.logging import get_logger

log = get_logger("ingestion")

def run_providers(providers: List[Provider]) -> list[dict]:
    results: list[dict] = []
    for p in providers:
        log.info("Rodando provider: %s", p.name)
        try:
            results.append(p.fetch())
        except Exception as e:
            log.warning("Falha no provider '%s': %s", p.name, e)
            continue
    return results
