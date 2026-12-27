"""Rate limits kept in Redis, so every server process sees the same counts."""
import math
import time
from uuid import uuid4

from app.cache import cache
from app.config import settings


class RateLimiter:
    """At most `times` hits for one key in any `seconds` window.

    Each key is a sorted set in Redis: members are hits, scores are their times.
    """

    def __init__(self, times: int, seconds: float, name: str = "default"):
        self.times = times
        self.seconds = seconds
        self.name = name

    def _key(self, key: str) -> str:
        return f"limit:{self.name}:{key}"

    def wait(self, key: str) -> int:
        """0 if the key may go on, else how many seconds to wait."""
        k, now = self._key(key), time.time()
        cache.zremrangebyscore(k, 0, now - self.seconds)          # forget hits older than the window
        if cache.zcard(k) < self.times:
            return 0
        oldest = cache.zrange(k, 0, 0, withscores=True)[0][1]
        return math.ceil(oldest + self.seconds - now)

    def hit(self, key: str) -> None:
        k = self._key(key)
        cache.zadd(k, {uuid4().hex: time.time()})
        cache.pexpire(k, math.ceil(self.seconds * 1000))          # Redis deletes the key when nobody hits it

    def reset(self, key: str) -> None:
        cache.delete(self._key(key))


login_limiter = RateLimiter(settings.login_attempts, 60, name="login")
action_limiter = RateLimiter(settings.actions_per_minute, 60, name="action")
