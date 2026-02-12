from playwright.sync_api import sync_playwright
from app.core.config import settings

class BaseScraper:
    def __enter__(self):
        self.pw = sync_playwright().start()
        self.browser = self.pw.chromium.launch(
            headless=settings.HEADLESS,
            slow_mo=settings.SLOW_MO_MS if settings.SLOW_MO_MS > 0 else None,
        )
        self.page = self.browser.new_page()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.browser.close()
        self.pw.stop()
