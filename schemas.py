from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    library_card_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    library_card_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Books(BaseModel):
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre: Optional[str]=None
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    created_by: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadBooks(BaseModel):
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre: Optional[str]=None
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    created_by: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Inventory(BaseModel):
    book_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    location_shelf: Optional[str]=None
    status: Optional[str]=None
    last_restock_date: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadInventory(BaseModel):
    book_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    location_shelf: Optional[str]=None
    status: Optional[str]=None
    last_restock_date: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Loans(BaseModel):
    book_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_date: Optional[Any]=None
    due_date: Optional[Any]=None
    return_date: Optional[Any]=None
    status: Optional[str]=None
    fine_amount: Optional[float]=None
    created_by: Optional[int]=None
    updated_at: Optional[Any]=None


class ReadLoans(BaseModel):
    book_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_date: Optional[Any]=None
    due_date: Optional[Any]=None
    return_date: Optional[Any]=None
    status: Optional[str]=None
    fine_amount: Optional[float]=None
    created_by: Optional[int]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class StudySlots(BaseModel):
    slot_name: Optional[str]=None
    capacity: Optional[int]=None
    is_available: Optional[int]=None
    location_area: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadStudySlots(BaseModel):
    slot_name: Optional[str]=None
    capacity: Optional[int]=None
    is_available: Optional[int]=None
    location_area: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class SlotBookings(BaseModel):
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    booking_date: Optional[datetime.date]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    status: Optional[str]=None
    check_in_time: Optional[Any]=None
    check_out_time: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadSlotBookings(BaseModel):
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    booking_date: Optional[datetime.date]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    status: Optional[str]=None
    check_in_time: Optional[Any]=None
    check_out_time: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostInventory(BaseModel):
    book_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    location_shelf: Optional[str]=None
    status: Optional[str]=None
    last_restock_date: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBooks(BaseModel):
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre: Optional[str]=None
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    created_by: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoans(BaseModel):
    book_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_date: Optional[str]=None
    due_date: Optional[str]=None
    return_date: Optional[str]=None
    status: Optional[str]=None
    fine_amount: Optional[Any]=None
    created_by: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    library_card_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    library_card_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudySlots(BaseModel):
    slot_name: Optional[str]=None
    capacity: Optional[int]=None
    is_available: Optional[int]=None
    location_area: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudySlotsId(BaseModel):
    id: Optional[int]=None
    slot_name: Optional[str]=None
    capacity: Optional[int]=None
    is_available: Optional[int]=None
    location_area: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoansId(BaseModel):
    id: Optional[int]=None
    book_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_date: Optional[str]=None
    due_date: Optional[str]=None
    return_date: Optional[str]=None
    status: Optional[str]=None
    fine_amount: Optional[Any]=None
    created_by: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSlotBookings(BaseModel):
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    booking_date: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    status: Optional[str]=None
    check_in_time: Optional[str]=None
    check_out_time: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSlotBookingsId(BaseModel):
    id: Optional[int]=None
    slot_id: Optional[int]=None
    user_id: Optional[int]=None
    booking_date: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    status: Optional[str]=None
    check_in_time: Optional[str]=None
    check_out_time: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryId(BaseModel):
    id: Optional[int]=None
    book_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    location_shelf: Optional[str]=None
    status: Optional[str]=None
    last_restock_date: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBooksId(BaseModel):
    id: Optional[int]=None
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre: Optional[str]=None
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    created_by: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

