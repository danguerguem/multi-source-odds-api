from fastapi import APIRouter
from app.services.odds_service import get_odds
from app.ingestion.providers.bet365 import Bet365Provider
from app.ingestion.providers.sportingbet import SportingBetProvider
from app.ingestion.providers.betano import BetanoProvider
from app.ingestion.providers.odds_api import OddsApiProvider
from app.ingestion.providers.espn_scoreboard import EspnScoreboardProvider
from app.processing.value import overround

router = APIRouter(prefix="/jogos", tags=["Jogos"])

@router.get("")
def jogos():
    providers = [
        OddsApiProvider(),
        EspnScoreboardProvider(),
    ]
    return get_odds(providers)

@router.get("/live")
def jogos_live():
    data = jogos()  # reaproveita o endpoint
    events = data["jogos"][0]["events"]
    live = [e for e in events if str(e.get("status", "")).lower() in ["second half", "first half", "intervalo", "ao vivo"]]
    data["jogos"][0]["events"] = live
    return data

@router.get("/value-bets")
def value_bets():
    data = jogos()
    out = []
    for e in data["jogos"][0]["events"]:
        best = e.get("best_odds")
        if not best:
            continue
        ov = overround(best)
        if ov and ov < 1.05:   # threshold simples
            e["overround"] = ov
            out.append(e)

    data["jogos"][0]["events"] = out
    return data
