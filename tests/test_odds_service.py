from app.services import odds_service

def test_falha_em_uma_casa_nao_quebra_tudo(monkeypatch):
    # Simula falha do provider Bet365 sem derrubar tudo.
    from app.ingestion.providers import bet365 as bet365_mod

    def fake_fetch(self):
        raise Exception("Site fora do ar")

    monkeypatch.setattr(bet365_mod.Bet365Provider, "fetch", fake_fetch)

    from app.ingestion.providers.sportingbet import SportingBetProvider
    from app.ingestion.providers.betano import BetanoProvider
    providers = [bet365_mod.Bet365Provider(), SportingBetProvider(), BetanoProvider()]

    result = odds_service.get_odds(providers)

    casas = result["jogos"][0]["casas"]
    nomes = [c["casa"] for c in casas]

    assert "Bet365" not in nomes
    assert "SportingBet" in nomes
    assert "Betano" in nomes
