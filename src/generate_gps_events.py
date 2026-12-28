import json
import random
import math
import uuid

from datetime import datetime, timedelta, timezone
from pathlib import Path 

CITIES = {
    "Munich": (48.1351, 11.5820),
    "Landshut": (48.5442, 12.1469),
    "Freising": (48.4029, 11.7488),
    "Regensburg": (49.0134, 12.1016),
    "Ingolstadt": (48.7665, 11.4258),
    "Neufahrn in Niederbayern": (48.7350, 12.1870)
}

## Haversine formula  --Calculate geographical distances
def haversine_distance(lat1, lon1, lat2, lon2):

    earth_radius = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return earth_radius * c

##test the function
distance = haversine_distance(
    48.5442,
    12.1469,
    48.1351,
    11.5820
)

print(round(distance, 2))


##generate gps positions
def interpolate_position(start, end, progress):

    latitude = (
        start[0]
        + (end[0] - start[0]) * progress
    )

    longitude = (
        start[1]
        + (end[1] - start[1]) * progress
    )

    return (
        round(latitude, 6),
        round(longitude, 6)
    )

##test the gps position function
position = interpolate_position(
    CITIES["Landshut"],
    CITIES["Munich"],
    0.5
)

print(position)

##uuid event identifiers
event_id = str(uuid.uuid4())
print(event_id)


##create a class to group aatibutes and functions
class DeliverySimulator:

    def __init__(
        self,
        delivery_id,
        driver_id,
        pickup_city,
        destination_city
    ):

        self.delivery_id = delivery_id
        self.driver_id = driver_id
        self.pickup_city = pickup_city
        self.destination_city = destination_city


##test class
delivery = DeliverySimulator(
    "SIM-00001",
    "DRV-001",
    "Landshut",
    "Munich"
)

print(delivery.delivery_id)
