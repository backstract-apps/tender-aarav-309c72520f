from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_inventory(db: Session, raw_data: schemas.PostInventory):
    book_id: int = raw_data.book_id
    total_copies: int = raw_data.total_copies
    available_copies: int = raw_data.available_copies
    location_shelf: str = raw_data.location_shelf
    status: str = raw_data.status
    last_restock_date: str = raw_data.last_restock_date
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "book_id": book_id,
        "updated_at": updated_at,
        "total_copies": total_copies,
        "location_shelf": location_shelf,
        "available_copies": available_copies,
        "last_restock_date": last_restock_date,
    }
    new_inventory = models.Inventory(**record_to_be_added)
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    inventory_inserted_record = new_inventory.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_inserted_record": inventory_inserted_record},
    }
    return res


async def get_inventory(db: Session):

    query = db.query(models.Inventory)

    inventory_all = query.all()
    inventory_all = (
        [new_data.to_dict() for new_data in inventory_all]
        if inventory_all
        else inventory_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_all": inventory_all},
    }
    return res


async def post_books(db: Session, raw_data: schemas.PostBooks):
    title: str = raw_data.title
    author: str = raw_data.author
    isbn: str = raw_data.isbn
    publication_year: int = raw_data.publication_year
    publisher: str = raw_data.publisher
    genre: str = raw_data.genre
    description: str = raw_data.description
    cover_image_url: str = raw_data.cover_image_url
    created_by: int = raw_data.created_by
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "isbn": isbn,
        "genre": genre,
        "title": title,
        "author": author,
        "publisher": publisher,
        "created_at": created_at,
        "created_by": created_by,
        "updated_at": updated_at,
        "description": description,
        "cover_image_url": cover_image_url,
        "publication_year": publication_year,
    }
    new_books = models.Books(**record_to_be_added)
    db.add(new_books)
    db.commit()
    db.refresh(new_books)
    books_inserted_record = new_books.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_inserted_record": books_inserted_record},
    }
    return res


async def get_inventory_id(db: Session, id: int):

    query = db.query(models.Inventory)
    query = query.filter(and_(models.Inventory.id == id))

    inventory_one = query.first()

    inventory_one = (
        (
            inventory_one.to_dict()
            if hasattr(inventory_one, "to_dict")
            else vars(inventory_one)
        )
        if inventory_one
        else inventory_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_one": inventory_one},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def delete_inventory_id(db: Session, id: int):

    query = db.query(models.Inventory)
    query = query.filter(and_(models.Inventory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inventory_deleted = record_to_delete.to_dict()
    else:
        inventory_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_deleted": inventory_deleted},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_slot_bookings(db: Session):

    query = db.query(models.SlotBookings)

    slot_bookings_all = query.all()
    slot_bookings_all = (
        [new_data.to_dict() for new_data in slot_bookings_all]
        if slot_bookings_all
        else slot_bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"slot_bookings_all": slot_bookings_all},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_books(db: Session):

    query = db.query(models.Books)

    books_all = query.all()
    books_all = (
        [new_data.to_dict() for new_data in books_all] if books_all else books_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_all": books_all},
    }
    return res


async def get_books_id(db: Session, id: int):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    books_one = query.first()

    books_one = (
        (books_one.to_dict() if hasattr(books_one, "to_dict") else vars(books_one))
        if books_one
        else books_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_one": books_one},
    }
    return res


async def get_slot_bookings_id(db: Session, id: int):

    query = db.query(models.SlotBookings)
    query = query.filter(and_(models.SlotBookings.id == id))

    slot_bookings_one = query.first()

    slot_bookings_one = (
        (
            slot_bookings_one.to_dict()
            if hasattr(slot_bookings_one, "to_dict")
            else vars(slot_bookings_one)
        )
        if slot_bookings_one
        else slot_bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"slot_bookings_one": slot_bookings_one},
    }
    return res


async def delete_books_id(db: Session, id: int):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        books_deleted = record_to_delete.to_dict()
    else:
        books_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_deleted": books_deleted},
    }
    return res


async def get_loans(db: Session):

    query = db.query(models.Loans)

    loans_all = query.all()
    loans_all = (
        [new_data.to_dict() for new_data in loans_all] if loans_all else loans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_all": loans_all},
    }
    return res


async def post_loans(db: Session, raw_data: schemas.PostLoans):
    book_id: int = raw_data.book_id
    user_id: int = raw_data.user_id
    loan_date: str = raw_data.loan_date
    due_date: str = raw_data.due_date
    return_date: str = raw_data.return_date
    status: str = raw_data.status
    fine_amount: float = raw_data.fine_amount
    created_by: int = raw_data.created_by
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "book_id": book_id,
        "user_id": user_id,
        "due_date": due_date,
        "loan_date": loan_date,
        "created_by": created_by,
        "updated_at": updated_at,
        "fine_amount": fine_amount,
        "return_date": return_date,
    }
    new_loans = models.Loans(**record_to_be_added)
    db.add(new_loans)
    db.commit()
    db.refresh(new_loans)
    loans_inserted_record = new_loans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_inserted_record": loans_inserted_record},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    library_card_number: str = raw_data.library_card_number
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "role_id": role_id,
        "username": username,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "phone_number": phone_number,
        "password_hash": password_hash,
        "library_card_number": library_card_number,
    }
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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    library_card_number: str = raw_data.library_card_number
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "role_id": role_id,
            "username": username,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "phone_number": phone_number,
            "password_hash": password_hash,
            "library_card_number": library_card_number,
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


async def get_study_slots(db: Session):

    query = db.query(models.StudySlots)

    study_slots_all = query.all()
    study_slots_all = (
        [new_data.to_dict() for new_data in study_slots_all]
        if study_slots_all
        else study_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_slots_all": study_slots_all},
    }
    return res


async def post_study_slots(db: Session, raw_data: schemas.PostStudySlots):
    slot_name: str = raw_data.slot_name
    capacity: int = raw_data.capacity
    is_available: int = raw_data.is_available
    location_area: str = raw_data.location_area
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "capacity": capacity,
        "slot_name": slot_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_available": is_available,
        "location_area": location_area,
    }
    new_study_slots = models.StudySlots(**record_to_be_added)
    db.add(new_study_slots)
    db.commit()
    db.refresh(new_study_slots)
    study_slots_inserted_record = new_study_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_slots_inserted_record": study_slots_inserted_record},
    }
    return res


async def put_study_slots_id(db: Session, raw_data: schemas.PutStudySlotsId):
    id: int = raw_data.id
    slot_name: str = raw_data.slot_name
    capacity: int = raw_data.capacity
    is_available: int = raw_data.is_available
    location_area: str = raw_data.location_area
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.StudySlots)
    query = query.filter(and_(models.StudySlots.id == id))
    study_slots_edited_record = query.first()

    if study_slots_edited_record:
        for key, value in {
            "id": id,
            "capacity": capacity,
            "slot_name": slot_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_available": is_available,
            "location_area": location_area,
        }.items():
            setattr(study_slots_edited_record, key, value)

        db.commit()
        db.refresh(study_slots_edited_record)

        study_slots_edited_record = (
            study_slots_edited_record.to_dict()
            if hasattr(study_slots_edited_record, "to_dict")
            else vars(study_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_slots_edited_record": study_slots_edited_record},
    }
    return res


async def delete_study_slots_id(db: Session, id: int):

    query = db.query(models.StudySlots)
    query = query.filter(and_(models.StudySlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        study_slots_deleted = record_to_delete.to_dict()
    else:
        study_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_slots_deleted": study_slots_deleted},
    }
    return res


async def get_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    loans_one = query.first()

    loans_one = (
        (loans_one.to_dict() if hasattr(loans_one, "to_dict") else vars(loans_one))
        if loans_one
        else loans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_one": loans_one},
    }
    return res


async def put_loans_id(db: Session, raw_data: schemas.PutLoansId):
    id: int = raw_data.id
    book_id: int = raw_data.book_id
    user_id: int = raw_data.user_id
    loan_date: str = raw_data.loan_date
    due_date: str = raw_data.due_date
    return_date: str = raw_data.return_date
    status: str = raw_data.status
    fine_amount: float = raw_data.fine_amount
    created_by: int = raw_data.created_by
    updated_at: str = raw_data.updated_at

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))
    loans_edited_record = query.first()

    if loans_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "book_id": book_id,
            "user_id": user_id,
            "due_date": due_date,
            "loan_date": loan_date,
            "created_by": created_by,
            "updated_at": updated_at,
            "fine_amount": fine_amount,
            "return_date": return_date,
        }.items():
            setattr(loans_edited_record, key, value)

        db.commit()
        db.refresh(loans_edited_record)

        loans_edited_record = (
            loans_edited_record.to_dict()
            if hasattr(loans_edited_record, "to_dict")
            else vars(loans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_edited_record": loans_edited_record},
    }
    return res


async def delete_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loans_deleted = record_to_delete.to_dict()
    else:
        loans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_deleted": loans_deleted},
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


async def post_slot_bookings(db: Session, raw_data: schemas.PostSlotBookings):
    slot_id: int = raw_data.slot_id
    user_id: int = raw_data.user_id
    booking_date: datetime.date = raw_data.booking_date
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    status: str = raw_data.status
    check_in_time: str = raw_data.check_in_time
    check_out_time: str = raw_data.check_out_time
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "status": status,
        "slot_id": slot_id,
        "user_id": user_id,
        "end_time": end_time,
        "created_at": created_at,
        "start_time": start_time,
        "booking_date": booking_date,
        "check_in_time": check_in_time,
        "check_out_time": check_out_time,
    }
    new_slot_bookings = models.SlotBookings(**record_to_be_added)
    db.add(new_slot_bookings)
    db.commit()
    db.refresh(new_slot_bookings)
    slot_bookings_inserted_record = new_slot_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"slot_bookings_inserted_record": slot_bookings_inserted_record},
    }
    return res


async def delete_slot_bookings_id(db: Session, id: int):

    query = db.query(models.SlotBookings)
    query = query.filter(and_(models.SlotBookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        slot_bookings_deleted = record_to_delete.to_dict()
    else:
        slot_bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"slot_bookings_deleted": slot_bookings_deleted},
    }
    return res


async def get_study_slots_id(db: Session, id: int):

    query = db.query(models.StudySlots)
    query = query.filter(and_(models.StudySlots.id == id))

    study_slots_one = query.first()

    study_slots_one = (
        (
            study_slots_one.to_dict()
            if hasattr(study_slots_one, "to_dict")
            else vars(study_slots_one)
        )
        if study_slots_one
        else study_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_slots_one": study_slots_one},
    }
    return res


async def put_slot_bookings_id(db: Session, raw_data: schemas.PutSlotBookingsId):
    id: int = raw_data.id
    slot_id: int = raw_data.slot_id
    user_id: int = raw_data.user_id
    booking_date: datetime.date = raw_data.booking_date
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    status: str = raw_data.status
    check_in_time: str = raw_data.check_in_time
    check_out_time: str = raw_data.check_out_time
    created_at: str = raw_data.created_at

    query = db.query(models.SlotBookings)
    query = query.filter(and_(models.SlotBookings.id == id))
    slot_bookings_edited_record = query.first()

    if slot_bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "slot_id": slot_id,
            "user_id": user_id,
            "end_time": end_time,
            "created_at": created_at,
            "start_time": start_time,
            "booking_date": booking_date,
            "check_in_time": check_in_time,
            "check_out_time": check_out_time,
        }.items():
            setattr(slot_bookings_edited_record, key, value)

        db.commit()
        db.refresh(slot_bookings_edited_record)

        slot_bookings_edited_record = (
            slot_bookings_edited_record.to_dict()
            if hasattr(slot_bookings_edited_record, "to_dict")
            else vars(slot_bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"slot_bookings_edited_record": slot_bookings_edited_record},
    }
    return res


async def put_inventory_id(db: Session, raw_data: schemas.PutInventoryId):
    id: int = raw_data.id
    book_id: int = raw_data.book_id
    total_copies: int = raw_data.total_copies
    available_copies: int = raw_data.available_copies
    location_shelf: str = raw_data.location_shelf
    status: str = raw_data.status
    last_restock_date: str = raw_data.last_restock_date
    updated_at: str = raw_data.updated_at

    query = db.query(models.Inventory)
    query = query.filter(and_(models.Inventory.id == id))
    inventory_edited_record = query.first()

    if inventory_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "book_id": book_id,
            "updated_at": updated_at,
            "total_copies": total_copies,
            "location_shelf": location_shelf,
            "available_copies": available_copies,
            "last_restock_date": last_restock_date,
        }.items():
            setattr(inventory_edited_record, key, value)

        db.commit()
        db.refresh(inventory_edited_record)

        inventory_edited_record = (
            inventory_edited_record.to_dict()
            if hasattr(inventory_edited_record, "to_dict")
            else vars(inventory_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_edited_record": inventory_edited_record},
    }
    return res


async def put_books_id(db: Session, raw_data: schemas.PutBooksId):
    id: int = raw_data.id
    title: str = raw_data.title
    author: str = raw_data.author
    isbn: str = raw_data.isbn
    publication_year: int = raw_data.publication_year
    publisher: str = raw_data.publisher
    genre: str = raw_data.genre
    description: str = raw_data.description
    cover_image_url: str = raw_data.cover_image_url
    created_by: int = raw_data.created_by
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))
    books_edited_record = query.first()

    if books_edited_record:
        for key, value in {
            "id": id,
            "isbn": isbn,
            "genre": genre,
            "title": title,
            "author": author,
            "publisher": publisher,
            "created_at": created_at,
            "created_by": created_by,
            "updated_at": updated_at,
            "description": description,
            "cover_image_url": cover_image_url,
            "publication_year": publication_year,
        }.items():
            setattr(books_edited_record, key, value)

        db.commit()
        db.refresh(books_edited_record)

        books_edited_record = (
            books_edited_record.to_dict()
            if hasattr(books_edited_record, "to_dict")
            else vars(books_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_edited_record": books_edited_record},
    }
    return res
