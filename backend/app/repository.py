from datetime import datetime, timezone

from .models import Delivery, DeliveryStatus


deliveries: dict[str, Delivery] = {

    "DEL-00001": Delivery(
        delivery_id="DEL-00001",
        driver_id="DRV-001",
        pickup_city="Munich",
        destination_city="Landshut",
        latitude=48.3500,
        longitude=11.8500,
        status=DeliveryStatus.IN_TRANSIT,
        progress_pct=45,
        event_timestamp=datetime.now(timezone.utc)
    ),

    "DEL-00002": Delivery(
        delivery_id="DEL-00002",
        driver_id="DRV-002",
        pickup_city="Freising",
        destination_city="Regensburg",
        latitude=48.4000,
        longitude=11.7500,
        status=DeliveryStatus.PICKED_UP,
        progress_pct=0,
        event_timestamp=datetime.now(timezone.utc)
    )
}


event_history: dict[str, list[Delivery]] = {
    delivery_id: [delivery.model_copy(deep=True)]
    for delivery_id, delivery in deliveries.items()
}
