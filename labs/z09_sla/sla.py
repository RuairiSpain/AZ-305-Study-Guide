"""Composite availability. Runs offline. Inputs are examples, check current SLAs."""
def series(*a):
    p = 1
    for x in a: p *= x
    return p

def parallel(a, n=2):
    return 1 - (1 - a) ** n

front = 0.9999
region = series(0.9995, 0.9999)
for label, v in [("one region", series(front, region)), ("two regions", series(front, parallel(region)))]:
    print(f"{label:12} {v:.5%}  about {(1 - v) * 30 * 24 * 60:.1f} minutes a month")
