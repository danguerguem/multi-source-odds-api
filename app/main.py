from fastapi import FastAPI
from app.api.routes import health, jogos, sports

app = FastAPI(title="Odds Aggregator API", version="0.1.0")

@app.get("/")
def home():
    return {"msg": "Odds API no ar", "docs": "/docs", "health": "/health"}

app.include_router(health.router)
app.include_router(jogos.router)
app.include_router(sports.router)