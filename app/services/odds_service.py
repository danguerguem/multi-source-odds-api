from datetime import date
from typing import List
from app.ingestion.runner import run_providers
from app.ingestion.providers.base import Provider
from app.processing.normalizer import normalize
from app.processing.aggregator import aggregate
from app.storage import cache

def get_odds(providers: List[Provider]) -> dict:
    cache_key = "jogos:today"
    cached = cache.get(cache_key)
    if cached:
        return cached

    raw_list = run_providers(providers)
    print("RAW_LIST:", [r.get("source") for r in raw_list])

    normalized = [normalize(r) for r in raw_list]
    data_ref = date.today().isoformat()

    result = aggregate(normalized, data_ref=data_ref)

    cache.set(cache_key, result, ttl_seconds=60)
    return result
