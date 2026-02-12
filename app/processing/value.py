def implied_prob(odd):
    return (1 / odd) if odd and odd > 0 else None

def overround(best: dict):
    ps = []
    for k in ["casa", "empate", "fora"]:
        item = best.get(k) or {}
        odd = item.get("price")
        p = implied_prob(odd)
        if p:
            ps.append(p)
    return sum(ps) if ps else None
