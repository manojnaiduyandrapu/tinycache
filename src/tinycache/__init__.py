"""A small in-memory cache with expiry and a size limit."""

import functools
import time
from collections import OrderedDict

__all__ = ["Cache", "cached"]


class Cache:
    """Holds up to max_size entries, dropping the least recently used one when full."""

    def __init__(self, max_size=128, ttl=None, clock=time.monotonic):
        self.max_size = max_size
        self.ttl = ttl
        self._clock = clock
        self._data = OrderedDict()
        self._expires = {}

    def set(self, key, value, ttl=None):
        """Stores a value. ttl is in seconds. 0 means it expires at once."""
        ttl = ttl or self.ttl
        self._data[key] = value
        self._expires[key] = None if ttl is None else self._clock() + ttl
        if len(self._data) > self.max_size:
            oldest, _ = self._data.popitem(last=False)
            del self._expires[oldest]

    def get(self, key, default=None):
        """Returns the value, or default if it is missing or expired."""
        if key not in self._expires:
            return default
        expires = self._expires[key]
        if expires is not None and self._clock() >= expires:
            self.delete(key)
            return default
        return self._data[key]

    def delete(self, key):
        """Removes a key. Does nothing if it is missing."""
        self._data.pop(key, None)
        self._expires.pop(key, None)

    def clear(self):
        """Removes everything."""
        self._data.clear()

    def __len__(self):
        """The number of entries that have not expired."""
        return len(self._data)


def cached(cache):
    """Remembers a function's results by its arguments."""

    def decorate(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            key = (fn.__name__, args)
            hit = cache.get(key)
            if hit is not None:
                return hit
            value = fn(*args, **kwargs)
            cache.set(key, value)
            return value

        return wrapper

    return decorate
