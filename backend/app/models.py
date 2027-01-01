from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


class DeliveryStatus(str, Enum):

    ORDER_CREATED = "ORDER_CREATED"
    DRIVER_ASSIGNED = "DRIVER_ASSIGNED"
    PICKED_UP = "PICKED_UP"
    IN_TRANSIT = "IN_TRANSIT"
    DELIVERED = "DELIVERED"


class Delivery(BaseModel):

    delivery_id: str
    driver_id: str
    pickup_city: str
    destination_city: str

    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)

    status: DeliveryStatus

    progress_pct: float = Field(ge=0, le=100)

    event_timestamp: datetime
    model_config = ConfigDict(
    from_attributes=True)

class DeliveryEvent(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    event_id: str
    delivery_id: str
    latitude: float
    longitude: float
    status: DeliveryStatus
    progress_pct: float
    event_timestamp: datetime

class LocationUpdate(BaseModel):

    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)

    status: DeliveryStatus

    progress_pct: float = Field(ge=0, le=100)
