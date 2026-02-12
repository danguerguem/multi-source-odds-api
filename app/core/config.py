from pydantic import BaseModel
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv(dotenv_path=Path(__file__).resolve().parents[2] / ".env")

class Settings(BaseModel):
    ENV: str = os.getenv("ENV", "dev")
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
    SLOW_MO_MS: int = int(os.getenv("SLOW_MO_MS", "0"))
    ODDS_API_KEY: str = os.getenv("ODDS_API_KEY", "")

settings = Settings()