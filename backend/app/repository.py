from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from .db_models import DeliveryDB, DeliveryEventDB
from .models import Delivery, LocationUpdate


def list_deliveries(db: Session):

    statement = select(DeliveryDB).order_by(
        DeliveryDB.delivery_id
    )

    return db.scalars(statement).all()


def find_delivery(
    db: Session,
    delivery_id: str
):

    return db.get(
        DeliveryDB,
        delivery_id
    )


def add_event(
    db: Session,
    delivery: DeliveryDB
):

    event = DeliveryEventDB(
        delivery_id=delivery.delivery_id,
        latitude=delivery.latitude,
        longitude=delivery.longitude,
        status=delivery.status,
        progress_pct=delivery.progress_pct,
        event_timestamp=delivery.event_timestamp
    )

    db.add(event)


def create_delivery(
    db: Session,
    delivery: Delivery
):

    record = DeliveryDB(
        **delivery.model_dump()
    )

    db.add(record)
    db.flush()

    add_event(db, record)

    db.commit()

    db.refresh(record)

    return record


def update_location(
    db: Session,
    delivery: DeliveryDB,
    update: LocationUpdate
):

    delivery.latitude = update.latitude
    delivery.longitude = update.longitude
    delivery.status = update.status.value
    delivery.progress_pct = update.progress_pct

    delivery.event_timestamp = datetime.now(
        timezone.utc
    )

    add_event(db, delivery)

    db.commit()

    db.refresh(delivery)

    return delivery


def get_history(
    db: Session,
    delivery_id: str
):

    statement = (
        select(DeliveryEventDB)
        .where(
            DeliveryEventDB.delivery_id
            == delivery_id
        )
        .order_by(
            DeliveryEventDB.event_timestamp,
            DeliveryEventDB.event_id
        )
    )

    return db.scalars(statement).all()
