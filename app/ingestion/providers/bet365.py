from app.ingestion.providers.base import Provider
from app.scrapers.base import BaseScraper

class Bet365Provider(Provider):
    name = "Bet365"
    URL = "https://www.bet365.com/#/IP/B1"

    def fetch(self) -> dict:
        # POC: apenas valida que abriu a página e retorna uma amostra do DOM/texto.
        with BaseScraper() as s:
            s.page.goto(self.URL, timeout=60000)
            s.page.wait_for_load_state("networkidle", timeout=60000)
            sample = s.page.locator("body").inner_text(timeout=60000).splitlines()[:15]
            return {"casa": self.name, "link": s.page.url, "raw_sample": sample}
