import time
from functools import lru_cache, wraps


def flagged_cache_ttl(maxsize=128, ttl=90):
    def decorator(func):
        @lru_cache(maxsize=maxsize)
        def cached(_time_bucket, *args, **kwargs):
            return func(*args, **kwargs)

        @wraps(func)
        def wrapper(*args, **kwargs):
            bucket = round(time.time() / ttl)
            before = cached.cache_info().hits
            result = cached(bucket, *args, **kwargs)
            after = cached.cache_info().hits
            return result, after > before

        wrapper.cache_clear = cached.cache_clear
        wrapper.cache_info = cached.cache_info
        return wrapper

    return decorator
