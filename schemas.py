from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Spots(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    rating: Optional[float]=None
    created_at: Optional[Any]=None


class ReadSpots(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    rating: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Favorites(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFavorites(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostFavorites(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFavoritesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    date: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSpots(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    rating: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSpotsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    image_url: Optional[str]=None
    rating: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    date: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetFavoritesIdQueryParams(BaseModel):
    """Query parameter validation for get_favorites_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFavoritesIdQueryParams(BaseModel):
    """Query parameter validation for delete_favorites_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
