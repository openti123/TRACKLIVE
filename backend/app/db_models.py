from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    String,
    Float,
    DateTime,
    ForeignKey,
    CheckConstraint,
    Index
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column
)

from .database import Base


class DeliveryDB(Base):

    __tablename__ = "deliveries"

    delivery_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    driver_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    pickup_city: Mapped[str] = mapped_column(
        String(100)
    )

    destination_city: Mapped[str] = mapped_column(
        String(100)
    )

    latitude: Mapped[float] = mapped_column(Float)

    longitude: Mapped[float] = mapped_column(Float)

    status: Mapped[str] = mapped_column(
        String(30),
        index=True
    )

    progress_pct: Mapped[float] = mapped_column(Float)

    event_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )

    __table_args__ = (
        CheckConstraint(
            "latitude BETWEEN -90 AND 90"
        ),
        CheckConstraint(
            "longitude BETWEEN -180 AND 180"
        ),
        CheckConstraint(
            "progress_pct BETWEEN 0 AND 100"
        ),
    )


class DeliveryEventDB(Base):

    __tablename__ = "delivery_events"

    event_id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4())
    )

    delivery_id: Mapped[str] = mapped_column(
        ForeignKey("deliveries.delivery_id"),
        nullable=False
    )

    latitude: Mapped[float] = mapped_column(Float)

    longitude: Mapped[float] = mapped_column(Float)

    status: Mapped[str] = mapped_column(String(30))

    progress_pct: Mapped[float] = mapped_column(Float)

    event_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )

    __table_args__ = (
        Index(
            "ix_delivery_events_history",
            "delivery_id",
            "event_timestamp"
        ),
        CheckConstraint(
            "latitude BETWEEN -90 AND 90"
        ),
        CheckConstraint(
            "longitude BETWEEN -180 AND 180"
        ),
        CheckConstraint(
            "progress_pct BETWEEN 0 AND 100"
        ),
    )
