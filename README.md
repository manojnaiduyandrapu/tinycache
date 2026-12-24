# tinycache

A small in-memory cache with expiry and a size limit.

```python
from tinycache import Cache, cached

c = Cache(max_size=100, ttl=60)
c.set("a", 1)
c.get("a")  # 1
```

This is a practice repo for [repo-caretaker](https://github.com/manojnaiduyandrapu/repo-caretaker), and it contains bugs on purpose. Please don't use it for real work.
