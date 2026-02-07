import redis
import json

# Connect to Redis server.
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# read
# Fetch raw JSON.
# Convert string → dict.
def get_cache(key: str):
    value = redis_client.get(key)
    return json.loads(value) if value else None


# Save.
# Save with expiry.
def set_cache(key: str, value, ttl=60):
    redis_client.setex(key, ttl, json.dumps(value))

# Delete
# clear cache
def delete_cache(key: str):
    redis_client.delete(key)



# Redis is:
#  a super-fast in-memory key/value database.