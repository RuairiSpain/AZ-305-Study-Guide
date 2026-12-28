"""Check an address plan for overlap. Runs offline."""
import ipaddress, itertools
# spoke-dev overlaps spoke-prod on purpose: fix it
plan = {"on-prem": "10.0.0.0/16", "hub": "10.10.0.0/22", "spoke-prod": "10.20.0.0/22",
        "spoke-dev": "10.20.2.0/24"}
nets = {k: ipaddress.ip_network(v) for k, v in plan.items()}
for (a, x), (b, y) in itertools.combinations(nets.items(), 2):
    if x.overlaps(y): print("overlap:", a, x, "and", b, y)
