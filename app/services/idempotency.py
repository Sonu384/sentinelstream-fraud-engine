import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def get_idempotent_response(key: str):
    """
    Check if an idempotency key already exists.
    """
    value = redis_client.get(key)
    if value:
        return json.loads(value)
    return None


def store_idempotent_response(key: str, response: dict, ttl: int = 3600):
    """
    Store response against idempotency key.
    """
    redis_client.setex(
        key,
        ttl,
        json.dumps(response)
    )
