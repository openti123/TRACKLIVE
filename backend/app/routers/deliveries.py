from fastapi import (
    APIRouter,
    HTTPException,
    Depends
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from ..database import get_db
from ..models import (
    Delivery,
    LocationUpdate,
    DeliveryEvent
)

from .. import repository


router = APIRouter(
    prefix="/deliveries",
    tags=["Deliveries"]
)


def require_delivery(
    db: Session,
    delivery_id: str
):

    delivery = repository.find_delivery(
        db,
        delivery_id
    )

    if delivery is None:

        raise HTTPException(
            status_code=404,
            detail="Delivery not found"
        )

    return delivery


@router.get("/", response_model=list[Delivery])
def get_deliveries(
    db: Session = Depends(get_db)
):

    return repository.list_deliveries(db)


@router.get("/{delivery_id}", response_model=Delivery)
def get_delivery(
    delivery_id: str,
    db: Session = Depends(get_db)
):

    return require_delivery(db, delivery_id)


@router.get("/{delivery_id}/location")
def get_location(
    delivery_id: str,
    db: Session = Depends(get_db)
):

    delivery = require_delivery(db, delivery_id)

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
    response_model=list[DeliveryEvent]
)
def get_history(
    delivery_id: str,
    db: Session = Depends(get_db)
):

    require_delivery(db, delivery_id)

    return repository.get_history(
        db,
        delivery_id
    )


@router.post(
    "/",
    response_model=Delivery,
    status_code=201
)
def create_delivery(
    delivery: Delivery,
    db: Session = Depends(get_db)
):

    if repository.find_delivery(
        db,
        delivery.delivery_id
    ):

        raise HTTPException(
            status_code=409,
            detail="Delivery already exists"
        )

    try:

        return repository.create_delivery(
            db,
            delivery
        )

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Delivery conflicts with database constraints"
        )


@router.patch(
    "/{delivery_id}/location",
    response_model=Delivery
)
def update_location(
    delivery_id: str,
    update: LocationUpdate,
    db: Session = Depends(get_db)
):

    delivery = require_delivery(db, delivery_id)

    return repository.update_location(
        db,
        delivery,
        update
    )
