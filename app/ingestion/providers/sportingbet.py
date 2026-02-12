from app.ingestion.providers.base import Provider

class SportingBetProvider(Provider):
    name = "SportingBet"

    def fetch(self) -> dict:
        # Placeholder (sem scraping ainda)
        return {
            "casa": self.name,
            "link": "https://www.sportingbet.com",
            "raw_sample": ["placeholder: implementar scraping depois"]
        }
