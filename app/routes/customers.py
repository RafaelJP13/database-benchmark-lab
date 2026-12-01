import time

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Customer

router = APIRouter(prefix="/customers", tags=["Customers"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_customers(
    limit: int = Query(100, ge=1, le=10000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    total_start = time.perf_counter()

    # 1. Database execution and fetching
    database_start = time.perf_counter()

    query = (
        select(Customer)
        .order_by(Customer.id)
        .limit(limit)
        .offset(offset)
    )

    customers = db.execute(query).scalars().all()

    database_end = time.perf_counter()

    # 2. Serialization
    serialization_start = time.perf_counter()

    data = [
        {
            "id": customer.id,
            "name": customer.name,
            "email": customer.email,
            "age": customer.age,
            "city": customer.city,
            "created_at": customer.created_at.isoformat()
            if customer.created_at else None
        }
        for customer in customers
    ]

    serialization_end = time.perf_counter()

    # 3. Total application processing
    total_end = time.perf_counter()

    database_time = (database_end - database_start) * 1000
    serialization_time = (serialization_end - serialization_start) * 1000
    total_time = (total_end - total_start) * 1000

    return {
        "data": data,
        "performance": {
            "database_time_ms": round(database_time, 3),
            "serialization_time_ms": round(serialization_time, 3),
            "total_processing_time_ms": round(total_time, 3)
        },
        "metadata": {
            "records_returned": len(data),
            "limit": limit,
            "offset": offset
        }
    }