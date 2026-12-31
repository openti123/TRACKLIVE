from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException

from ..models import Delivery, LocationUpdate
from ..repository import deliveries, event_history


router = APIRouter(
    prefix="/deliveries",
    tags=["Deliveries"]
)


@router.get("/", response_model=list[Delivery])
def get_deliveries():

    return list(deliveries.values())


@router.get("/{delivery_id}", response_model=Delivery)
def get_delivery(delivery_id: str):

    if delivery_id not in deliveries:

        raise HTTPException(
            status_code=404,
            detail="Delivery not found"
        )

    return deliveries[delivery_id]


@router.get("/{delivery_id}/location")
def get_location(delivery_id: str):

    delivery = get_delivery(delivery_id)

    return {
        "delivery_id": delivery.delivery_id,
        "latitude": delivery.latitude,
        "longitude": delivery.longitude,
        "status": delivery.status,
        "progress_pct": delivery.progress_pct,
        "event_timestamp": delivery.event_timestamp
    }


@router.get(
    "/{delivery_id}/history",
    response_model=list[Delivery]
)
def get_history(delivery_id: str):

    get_delivery(delivery_id)

    return event_history[delivery_id]

@router.post(
    "/",
    response_model=Delivery,
    status_code=201
)
def create_delivery(delivery: Delivery):

    if delivery.delivery_id in deliveries:

        raise HTTPException(
            status_code=409,
            detail="Delivery already exists"
        )

    deliveries[delivery.delivery_id] = delivery

    event_history[delivery.delivery_id] = [
        delivery.model_copy(deep=True)
    ]

    return delivery
@router.patch(
    "/{delivery_id}/location",
    response_model=Delivery
)
def update_location(
    delivery_id: str,
    update: LocationUpdate
):

    delivery = get_delivery(delivery_id)

    updated_delivery = delivery.model_copy(
        update={
            "latitude": update.latitude,
            "longitude": update.longitude,
            "status": update.status,
            "progress_pct": update.progress_pct,
            "event_timestamp": datetime.now(timezone.utc)
        }
    )

    deliveries[delivery_id] = updated_delivery

    event_history[delivery_id].append(
        updated_delivery.model_copy(deep=True)
    )

    return updated_delivery
