from sqlalchemy.orm import Session
from fastapi import Response, status
from api.models import models


def create(db: Session, sandwich):
    db_item = models.Sandwich(
        sandwich_name=sandwich.sandwich_name,
        price=float(sandwich.price)
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def read_all(db: Session):
    return db.query(models.Sandwich).all()


def read_one(db: Session, sandwich_id: int):
    return db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()


def update(db: Session, sandwich_id: int, sandwich):
    db_item = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)

    update_data = {}
    if sandwich.sandwich_name is not None:
        update_data["sandwich_name"] = sandwich.sandwich_name
    if sandwich.price is not None:
        update_data["price"] = float(sandwich.price)

    db_item.update(update_data, synchronize_session=False)
    db.commit()
    return db_item.first()


def delete(db: Session, sandwich_id: int):
    db_item = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)