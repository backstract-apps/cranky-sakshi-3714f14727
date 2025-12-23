from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_favorites_id(db: Session, id: int):

    query = db.query(models.Favorites)
    query = query.filter(and_(models.Favorites.id == id))

    favorites_one = query.first()

    favorites_one = (
        (
            favorites_one.to_dict()
            if hasattr(favorites_one, "to_dict")
            else vars(favorites_one)
        )
        if favorites_one
        else favorites_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_one": favorites_one},
    }
    return res


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_favorites(db: Session, raw_data: schemas.PostFavorites):
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "spot_id": spot_id,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_favorites = models.Favorites(**record_to_be_added)
    db.add(new_favorites)
    db.commit()
    db.refresh(new_favorites)
    favorites_inserted_record = new_favorites.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_inserted_record": favorites_inserted_record},
    }
    return res


async def put_favorites_id(db: Session, raw_data: schemas.PutFavoritesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Favorites)
    query = query.filter(and_(models.Favorites.id == id))
    favorites_edited_record = query.first()

    if favorites_edited_record:
        for key, value in {
            "id": id,
            "spot_id": spot_id,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(favorites_edited_record, key, value)

        db.commit()
        db.refresh(favorites_edited_record)

        favorites_edited_record = (
            favorites_edited_record.to_dict()
            if hasattr(favorites_edited_record, "to_dict")
            else vars(favorites_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_edited_record": favorites_edited_record},
    }
    return res


async def delete_favorites_id(db: Session, id: int):

    query = db.query(models.Favorites)
    query = query.filter(and_(models.Favorites.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        favorites_deleted = record_to_delete.to_dict()
    else:
        favorites_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_deleted": favorites_deleted},
    }
    return res


async def get_spots(db: Session):

    query = db.query(models.Spots)

    spots_all = query.all()
    spots_all = (
        [new_data.to_dict() for new_data in spots_all] if spots_all else spots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spots_all": spots_all},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    date: str = convert_to_datetime(raw_data.date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "date": date,
        "status": status,
        "spot_id": spot_id,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_favorites(db: Session):

    query = db.query(models.Favorites)

    favorites_all = query.all()
    favorites_all = (
        [new_data.to_dict() for new_data in favorites_all]
        if favorites_all
        else favorites_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_all": favorites_all},
    }
    return res


async def post_spots(db: Session, raw_data: schemas.PostSpots):
    name: str = raw_data.name
    category: str = raw_data.category
    description: str = raw_data.description
    image_url: str = raw_data.image_url
    rating: float = raw_data.rating
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "rating": rating,
        "category": category,
        "image_url": image_url,
        "created_at": created_at,
        "description": description,
    }
    new_spots = models.Spots(**record_to_be_added)
    db.add(new_spots)
    db.commit()
    db.refresh(new_spots)
    spots_inserted_record = new_spots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spots_inserted_record": spots_inserted_record},
    }
    return res


async def delete_spots_id(db: Session, id: int):

    query = db.query(models.Spots)
    query = query.filter(and_(models.Spots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        spots_deleted = record_to_delete.to_dict()
    else:
        spots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spots_deleted": spots_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def get_spots_id(db: Session, id: int):

    query = db.query(models.Spots)
    query = query.filter(and_(models.Spots.id == id))

    spots_one = query.first()

    spots_one = (
        (spots_one.to_dict() if hasattr(spots_one, "to_dict") else vars(spots_one))
        if spots_one
        else spots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spots_one": spots_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    email: str = raw_data.email
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "email": email, "created_at": created_at}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_spots_id(db: Session, raw_data: schemas.PutSpotsId):
    id: int = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    description: str = raw_data.description
    image_url: str = raw_data.image_url
    rating: float = raw_data.rating
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Spots)
    query = query.filter(and_(models.Spots.id == id))
    spots_edited_record = query.first()

    if spots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "rating": rating,
            "category": category,
            "image_url": image_url,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(spots_edited_record, key, value)

        db.commit()
        db.refresh(spots_edited_record)

        spots_edited_record = (
            spots_edited_record.to_dict()
            if hasattr(spots_edited_record, "to_dict")
            else vars(spots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spots_edited_record": spots_edited_record},
    }
    return res


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    date: str = convert_to_datetime(raw_data.date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "status": status,
            "spot_id": spot_id,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()
        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res
