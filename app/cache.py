"""One Redis client for the whole app.

REDIS_URL set (on Render): a real Redis server, shared by every process.
REDIS_URL empty (your PC, the tests): fakeredis, a Redis that lives inside this Python process.
"""
import redis

from app.config import settings


def connect() -> redis.Redis:
    if settings.redis_url:
        return redis.Redis.from_url(settings.redis_url, decode_responses=True)
    from fakeredis import FakeRedis

    return FakeRedis(decode_responses=True)


cache = connect()
