import os
from datetime import datetime, timedelta

from maps import GoogleMapsClient, GoogleMapsConfig
from delivery_planner import group_orders


config = GoogleMapsConfig(api_key=os.getenv("GOOGLE_MAPS_API_KEY"))
client = GoogleMapsClient(config)


def process_deliveries(orders):

    trips = group_orders(orders)

    results = []

    for trip in trips:
        addresses = [o["address"] for o in trip]

        origin = addresses[0]
        waypoints = addresses[1:-1] if len(addresses) > 2 else []
        destination = addresses[-1] if len(addresses) > 1 else addresses[0]

        route = client.optimize_route(origin, waypoints, destination)

        if route.get("status") != "OK":
            raise Exception(f"Route optimization failed: {route}")

        legs = route.get("legs", [])
        now = datetime.now()

        enriched_orders = []
        current_time = now

        for i, order in enumerate(trip):
            if i < len(legs):
                duration_sec = legs[i].get("duration", {}).get("value", 600)
                travel_minutes = duration_sec // 60
            else:
                travel_minutes = 10 

            current_time += timedelta(minutes=travel_minutes)

            if i == 0:
                status = "preparing for delivery"
            else:
                status = "out for delivery"

            enriched_orders.append({
                "id": order["id"],
                "address": order["address"],
                "weight": order["weight"],
                "status": status,
                "eta": current_time.isoformat()
            })

        results.append({
            "trip_weight": sum(o["weight"] for o in trip),
            "num_orders": len(trip),
            "route": {
                "ordered_waypoints": route.get("ordered_waypoints"),
                "total_duration_mins": route.get("total_duration_mins"),
                "total_distance_meters": route.get("total_distance_meters")
            },
            "orders": enriched_orders
        })

    return {"trips": results}