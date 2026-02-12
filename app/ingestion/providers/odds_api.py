import httpx
from app.ingestion.providers.base import Provider
from app.core.config import settings

class OddsApiProvider(Provider):
    name = "TheOddsAPI"

    def fetch(self) -> dict:
        if not settings.ODDS_API_KEY:
            return {"source": self.name, "status": "missing_api_key", "events": []}

        sport = "soccer_brazil_campeonato"
        url = f"https://api.the-odds-api.com/v4/sports/{sport}/odds/"

        params = {
            "apiKey": settings.ODDS_API_KEY,
            "regions": "us",        # ✅ muda pra us só pra testar rápido
            "markets": "h2h",
            "oddsFormat": "decimal",
            "dateFormat": "iso"
        }

        r = httpx.get(url, params=params, timeout=20)

        if r.status_code != 200:
            return {
                "source": self.name,
                "status": "error",
                "http_status": r.status_code,
                "error_text": r.text[:800],
                "url": str(r.url)
            }

        return {"source": self.name, "status": "ok", "events": r.json()}
