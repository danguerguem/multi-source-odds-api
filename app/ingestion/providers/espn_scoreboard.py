import httpx
from datetime import date
from app.ingestion.providers.base import Provider

class EspnScoreboardProvider(Provider):
    name = "ESPN"

    def fetch(self) -> dict:
        # Brasileirão Série A costuma ser bra.1 (ESPN usa esse “slug” de liga)
        # Fonte: exemplos públicos de uso do endpoint /scoreboard :contentReference[oaicite:1]{index=1}
        league = "bra.1"
        today = date.today().strftime("%Y%m%d")

        url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/scoreboard"
        params = {"dates": today, "lang": "pt"}

        r = httpx.get(url, params=params, timeout=20)
        r.raise_for_status()
        data = r.json()

        events_out = []
        for ev in data.get("events", []):
            comp = (ev.get("competitions") or [{}])[0]
            competitors = comp.get("competitors") or []

            home = next((c for c in competitors if c.get("homeAway") == "home"), None)
            away = next((c for c in competitors if c.get("homeAway") == "away"), None)

            events_out.append({
                "event_id": ev.get("id"),
                "date": ev.get("date"),
                "home": (home or {}).get("team", {}).get("displayName"),
                "away": (away or {}).get("team", {}).get("displayName"),
                "status": (comp.get("status") or {}).get("type", {}).get("description"),
            })

        return {
            "source": self.name,
            "status": "ok",
            "link": url,
            "events": events_out,
        }
