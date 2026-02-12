import time
from typing import Any

_cache: dict[str, tuple[float, Any]] = {}

def get(key: str):
    item = _cache.get(key)
    if not item:
        return None
    expires_at, value = item
    if time.time() > expires_at:
        _cache.pop(key, None)
        return None
    return value

def set(key: str, value: Any, ttl_seconds: int = 60):
    _cache[key] = (time.time() + ttl_seconds, value)
