from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_id = Column(Integer, primary_key=False )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    library_card_number = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Books(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True, autoincrement=True )
    title = Column(String, primary_key=False )
    author = Column(String, primary_key=False )
    isbn = Column(String, primary_key=False )
    publication_year = Column(Integer, primary_key=False )
    publisher = Column(String, primary_key=False )
    genre = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    cover_image_url = Column(String, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Inventory(Base):
    __tablename__ = 'inventory'
    id = Column(Integer, primary_key=True, autoincrement=True )
    book_id = Column(Integer, primary_key=False )
    total_copies = Column(Integer, primary_key=False )
    available_copies = Column(Integer, primary_key=False )
    location_shelf = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    last_restock_date = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Loans(Base):
    __tablename__ = 'loans'
    id = Column(Integer, primary_key=True, autoincrement=True )
    book_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    loan_date = Column(String, primary_key=False )
    due_date = Column(String, primary_key=False )
    return_date = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    fine_amount = Column(Float, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_at = Column(String, primary_key=False )


class StudySlots(Base):
    __tablename__ = 'study_slots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    slot_name = Column(String, primary_key=False )
    capacity = Column(Integer, primary_key=False )
    is_available = Column(Integer, primary_key=False )
    location_area = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class SlotBookings(Base):
    __tablename__ = 'slot_bookings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    slot_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    booking_date = Column(Date, primary_key=False )
    start_time = Column(String, primary_key=False )
    end_time = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    check_in_time = Column(String, primary_key=False )
    check_out_time = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )


