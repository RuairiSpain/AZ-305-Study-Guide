"""Transfer time estimate. Runs offline."""
def days(tb, mbps, usable=0.7):
    return tb * 8e12 / (mbps * 1e6 * usable) / 86400
for tb, mbps in [(5, 500), (200, 1000), (500, 100)]:
    d = days(tb, mbps)
    print(f"{tb} TB at {mbps} Mbps: {d:.1f} days ->", "network" if d <= 14 else "consider Data Box")
