
import pandas as pd
import random

from faker import Faker
from datetime import datetime, timezone
from pathlib import Path

fake = Faker("de_DE")

random.seed(42)
Faker.seed(42)

cities = [
    "Munich",
    "Landshut",
    "Freising",
    "Ingolstadt",
    "Regensburg",
    "Neufahrn in Niederbayern"
]

statuses = [
    "ORDER_CREATED",
    "DRIVER_ASSIGNED",
    "PICKED_UP",
    "IN_TRANSIT",
    "DELIVERED"
]

deliveries = []

for i in range(1, 101):

    pickup, destination = random.sample(cities, 2)

    delivery = {
        "delivery_id": f"DEL-{i:05d}",
        "driver_id": f"DRV-{random.randint(1, 10):03d}",
        "pickup_city": pickup,
        "destination_city": destination,
        "latitude": round(random.uniform(48.1, 49.0), 6),
        "longitude": round(random.uniform(11.4, 12.2), 6),
        "status": random.choice(statuses),
        "event_timestamp": fake.date_time_between(
            start_date="-7d",
            end_date="now",
            tzinfo=timezone.utc
        ),
        "delivery_fee": round(random.uniform(5, 50), 2)
    }

    deliveries.append(delivery)

df = pd.DataFrame(deliveries)

output_path = Path("data/raw/deliveries.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Delivery dataset generated successfully!")
print(f"Total deliveries: {len(df)}")
print(df.head())

