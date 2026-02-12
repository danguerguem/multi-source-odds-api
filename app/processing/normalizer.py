def normalize(raw: dict) -> dict:
    src = raw.get("source")

    if src == "TheOddsAPI":
        out = []
        for event in raw.get("events", []):
            home = event.get("home_team")
            away = event.get("away_team")
            bookies = event.get("bookmakers", [])

            # pega a primeira odds "h2h" encontrada (MVP)
            odds_1x2 = None
            for b in bookies:
                markets = b.get("markets", [])
                h2h = next((m for m in markets if m.get("key") == "h2h"), None)
                if not h2h:
                    continue
                outcomes = h2h.get("outcomes", [])
                # outcomes vem como [{"name": "Team A", "price": 1.9}, {"name":"Draw","price":3.2}, {"name":"Team B","price":4.1}]
                # vamos mapear:
                casa = next((o for o in outcomes if o.get("name") == home), None)
                fora = next((o for o in outcomes if o.get("name") == away), None)
                empate = next((o for o in outcomes if o.get("name", "").lower() in ["draw", "empate"]), None)

                if casa and fora:
                    odds_1x2 = {
                        "casa": casa.get("price"),
                        "empate": empate.get("price") if empate else None,
                        "fora": fora.get("price"),
                        "bookmaker": b.get("title")
                    }
                    break

            out.append({
                "home": home,
                "away": away,
                "bookmakers": bookies,
                "odds_1x2": odds_1x2
            })

        return {"source": src, "status": raw.get("status", "ok"), "events": out}

    if src == "ESPN":
        return raw

    return raw