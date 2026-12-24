from tinycache import Cache, cached


def test_set_and_get():
    c = Cache()
    c.set("a", 1)
    assert c.get("a") == 1
    assert c.get("missing", "x") == "x"


def test_expiry():
    now = [0]
    c = Cache(ttl=10, clock=lambda: now[0])
    c.set("a", 1)
    now[0] = 10
    assert c.get("a") is None


def test_size_limit():
    c = Cache(max_size=2)
    for k in "abc":
        c.set(k, k)
    assert c.get("a") is None
    assert len(c) == 2


def test_cached_calls_once():
    calls = []

    @cached(Cache())
    def double(x):
        calls.append(x)
        return x * 2

    assert (double(2), double(2), calls) == (4, 4, [2])
