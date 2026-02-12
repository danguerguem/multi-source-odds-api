from unidecode import unidecode

def best_odds(bookmakers, home, away):
    best = {
        "casa": {"price": 0, "bookmaker": None},
        "empate": {"price": 0, "bookmaker": None},
        "fora": {"price": 0, "bookmaker": None},
    }

    for b in bookmakers:
        markets = b.get("markets", [])
        h2h = next((m for m in markets if m.get("key") == "h2h"), None)
        if not h2h:
            continue

        for o in h2h.get("outcomes", []):
            name = o.get("name")
            price = o.get("price")

            if _key(name) == _key(home) and price > best["casa"]["price"]:
                best["casa"] = {"price": price, "bookmaker": b["title"]}

            elif _key(name) == _key(away) and price > best["fora"]["price"]:
                best["fora"] = {"price": price, "bookmaker": b["title"]}

            elif _key(name).lower() in ["draw", "empate"] and price > best["empate"]["price"]:
                best["empate"] = {"price": price, "bookmaker": b["title"]}

    return best

def _key(team: str) -> str:
    if not team:
        return ""
    t = unidecode(team).lower().strip()
    # normalizações simples
    t = t.replace("-", " ")
    t = " ".join(t.split())
    return t

def aggregate(normalized_list: list[dict], data_ref: str) -> dict:
    espn = next((x for x in normalized_list if x.get("source") == "ESPN"), None)
    odds = next((x for x in normalized_list if x.get("source") == "TheOddsAPI"), None)

    espn_events = (espn or {}).get("events", [])
    odds_events = (odds or {}).get("events", [])

    # index das odds por (home, away)
    odds_map = {}
    for ev in odds_events:
        home = _key(ev.get("home"))
        away = _key(ev.get("away"))
        if home and away:
            odds_map[(home, away)] = ev

    merged_events = []
    for ev in espn_events:
        home = ev.get("home")
        away = ev.get("away")

        k = (_key(home), _key(away))
        odds_ev = odds_map.get(k)
        bookmakers = odds_ev.get("bookmakers", []) if odds_ev else []
        
        merged_events.append({
            "event_id": ev.get("event_id"),
            "date": ev.get("date"),
            "status": ev.get("status"),
            "home": home,
            "away": away,
            "best_odds": best_odds(bookmakers, home, away) if odds_ev else None,
            "bookmakers": bookmakers,
            "matched": bool(odds_ev),
        })


    return {
        "jogos": [
            {
                "data": data_ref,
                "events": merged_events,
                "sources": [
                    {"source": (espn or {}).get("source", "ESPN"), "status": (espn or {}).get("status", "ok")},
                    {"source": (odds or {}).get("source", "TheOddsAPI"), "status": (odds or {}).get("status", "missing")},
                ],
            }
        ]
    }
