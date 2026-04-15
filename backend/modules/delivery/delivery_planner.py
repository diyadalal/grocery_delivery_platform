MAX_ORDERS = 10
MAX_WEIGHT = 200

def group_orders(orders):
    trips = []
    current = []
    weight = 0

    for o in orders:
        if len(current) >= MAX_ORDERS or weight + o["weight"] > MAX_WEIGHT:
            trips.append(current)
            current = []
            weight = 0

        current.append(o)
        weight += o["weight"]

    if current:
        trips.append(current)

    return trips