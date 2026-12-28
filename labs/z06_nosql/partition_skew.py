"""Compare partition key choices for skew. Runs offline."""
import random, collections
random.seed(1)
orders = [{"tenant": "big" if random.random() < 0.6 else f"t{random.randrange(50)}",
           "user": f"u{random.randrange(5000)}", "day": "2026-12-27"} for _ in range(20000)]
for name, key in {"day": lambda o: o["day"], "tenant": lambda o: o["tenant"],
                  "tenant+user": lambda o: (o["tenant"], o["user"])}.items():
    c = collections.Counter(key(o) for o in orders)
    print(f"{name:12} keys={len(c):6} hottest={max(c.values()) / len(orders):.1%}")
