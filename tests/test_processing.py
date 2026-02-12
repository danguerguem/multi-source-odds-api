from app.processing.normalizer import normalize
from app.processing.aggregator import aggregate

def test_normalize_passthrough():
    raw = {"casa": "X", "raw_sample": ["a"]}
    assert normalize(raw) == raw

def test_aggregate_shape():
    out = aggregate([{"casa": "X"}], data_ref="2026-01-01")
    assert "jogos" in out
    assert out["jogos"][0]["data"] == "2026-01-01"
    assert out["jogos"][0]["casas"][0]["casa"] == "X"
