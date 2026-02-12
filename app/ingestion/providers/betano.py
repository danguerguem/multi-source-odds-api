from app.ingestion.providers.base import Provider

class BetanoProvider(Provider):
    name = "Betano"

    def fetch(self) -> dict:
        # Placeholder (sem scraping ainda)
        return {
            "casa": self.name,
            "link": "https://www.betano.com",
            "raw_sample": ["placeholder: implementar scraping depois"]
        }
