from fastapi import APIRouter
import httpx
from app.core.config import settings

router = APIRouter(prefix="/debug", tags=["Debug"])

@router.get("/odds-sports")
def odds_sports():
    if not settings.ODDS_API_KEY:
        return {"error": "missing_api_key"}

    url = "https://api.the-odds-api.com/v4/sports/"
    params = {"apiKey": settings.ODDS_API_KEY}

    r = httpx.get(url, params=params, timeout=20)
    r.raise_for_status()
    return r.json()
