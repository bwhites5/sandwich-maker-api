from sqlalchemy.orm import Session
from fastapi import Response, status
from api.models import models


def create(db: Session, order_detail):
    db_item = models.OrderDetail(
        order_id=order_detail.order_id,
        sandwich_id=order_detail.sandwich_id,
        amount=order_detail.amount
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def read_all(db: Session):
    return db.query(models.OrderDetail).all()


def read_one(db: Session, order_detail_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()


def update(db: Session, order_detail_id: int, order_detail):
    db_item = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)

    update_data = {}
    if order_detail.order_id is not None:
        update_data["order_id"] = order_detail.order_id
    if order_detail.sandwich_id is not None:
        update_data["sandwich_id"] = order_detail.sandwich_id
    if order_detail.amount is not None:
        update_data["amount"] = order_detail.amount

    db_item.update(update_data, synchronize_session=False)
    db.commit()
    return db_item.first()


def delete(db: Session, order_detail_id: int):
    db_item = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)