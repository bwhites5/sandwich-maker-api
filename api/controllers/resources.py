from sqlalchemy.orm import Session
from fastapi import Response, status
from api.models import models


def create(db: Session, resource):
    db_item = models.Resource(
        item=resource.item,
        amount=resource.amount
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def read_all(db: Session):
    return db.query(models.Resource).all()


def read_one(db: Session, resource_id: int):
    return db.query(models.Resource).filter(models.Resource.id == resource_id).first()


def update(db: Session, resource_id: int, resource):
    db_item = db.query(models.Resource).filter(models.Resource.id == resource_id)

    update_data = {}
    if resource.item is not None:
        update_data["item"] = resource.item
    if resource.amount is not None:
        update_data["amount"] = resource.amount

    db_item.update(update_data, synchronize_session=False)
    db.commit()
    return db_item.first()


def delete(db: Session, resource_id: int):
    db_item = db.query(models.Resource).filter(models.Resource.id == resource_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)