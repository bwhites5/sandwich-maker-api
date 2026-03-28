from sqlalchemy.orm import Session
from fastapi import Response, status
from api.models import models


def create(db: Session, recipe):
    db_item = models.Recipe(
        sandwich_id=recipe.sandwich_id,
        resource_id=recipe.resource_id,
        amount=recipe.amount
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def read_all(db: Session):
    return db.query(models.Recipe).all()


def read_one(db: Session, recipe_id: int):
    return db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()


def update(db: Session, recipe_id: int, recipe):
    db_item = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)

    update_data = {}
    if recipe.sandwich_id is not None:
        update_data["sandwich_id"] = recipe.sandwich_id
    if recipe.resource_id is not None:
        update_data["resource_id"] = recipe.resource_id
    if recipe.amount is not None:
        update_data["amount"] = recipe.amount

    db_item.update(update_data, synchronize_session=False)
    db.commit()
    return db_item.first()


def delete(db: Session, recipe_id: int):
    db_item = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)