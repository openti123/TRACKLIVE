import pytest

from datetime import datetime, timezone

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.main import app
from backend.app.database import (
    Base,
    get_db,
    DATABASE_URL
)

from backend.app.db_models import DeliveryDB

from sqlalchemy.engine import make_url


test_url = make_url(
    DATABASE_URL
).set(database="tracklive_test")

test_engine = create_engine(test_url)

TestingSession = sessionmaker(
    bind=test_engine,
    expire_on_commit=False
)


@pytest.fixture(autouse=True)
def setup_database():

    Base.metadata.create_all(test_engine)

    with TestingSession() as db:

        db.add(
            DeliveryDB(
                delivery_id="DEL-00001",
                driver_id="DRV-001",
                pickup_city="Munich",
                destination_city="Landshut",
                latitude=48.35,
                longitude=11.85,
                status="IN_TRANSIT",
                progress_pct=45,
                event_timestamp=datetime.now(
                    timezone.utc
                )
            )
        )

        db.commit()

    def override_get_db():

        db = TestingSession()

        try:
            yield db

        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:

        yield

    finally:

        app.dependency_overrides.pop(get_db, None)

        Base.metadata.drop_all(test_engine)
