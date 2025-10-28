from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/inventory/')
async def post_inventory(raw_data: schemas.PostInventory, db: Session = Depends(get_db)):
    try:
        return await service.post_inventory(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/inventory/')
async def get_inventory(db: Session = Depends(get_db)):
    try:
        return await service.get_inventory(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/books/')
async def post_books(raw_data: schemas.PostBooks, db: Session = Depends(get_db)):
    try:
        return await service.post_books(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/inventory/id/')
async def get_inventory_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_inventory_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/id/')
async def get_roles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_roles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/inventory/id/')
async def delete_inventory_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_inventory_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/')
async def get_roles(db: Session = Depends(get_db)):
    try:
        return await service.get_roles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/slot_bookings/')
async def get_slot_bookings(db: Session = Depends(get_db)):
    try:
        return await service.get_slot_bookings(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/roles/id/')
async def delete_roles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_roles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/books/')
async def get_books(db: Session = Depends(get_db)):
    try:
        return await service.get_books(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/books/id/')
async def get_books_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_books_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/slot_bookings/id/')
async def get_slot_bookings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_slot_bookings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/books/id/')
async def delete_books_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_books_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loans/')
async def get_loans(db: Session = Depends(get_db)):
    try:
        return await service.get_loans(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loans/')
async def post_loans(raw_data: schemas.PostLoans, db: Session = Depends(get_db)):
    try:
        return await service.post_loans(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/roles/')
async def post_roles(raw_data: schemas.PostRoles, db: Session = Depends(get_db)):
    try:
        return await service.post_roles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/roles/id/')
async def put_roles_id(raw_data: schemas.PutRolesId, db: Session = Depends(get_db)):
    try:
        return await service.put_roles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/study_slots/')
async def get_study_slots(db: Session = Depends(get_db)):
    try:
        return await service.get_study_slots(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/study_slots/')
async def post_study_slots(raw_data: schemas.PostStudySlots, db: Session = Depends(get_db)):
    try:
        return await service.post_study_slots(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/study_slots/id/')
async def put_study_slots_id(raw_data: schemas.PutStudySlotsId, db: Session = Depends(get_db)):
    try:
        return await service.put_study_slots_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/study_slots/id/')
async def delete_study_slots_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_study_slots_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loans/id/')
async def get_loans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loans/id/')
async def put_loans_id(raw_data: schemas.PutLoansId, db: Session = Depends(get_db)):
    try:
        return await service.put_loans_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loans/id/')
async def delete_loans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/slot_bookings/')
async def post_slot_bookings(raw_data: schemas.PostSlotBookings, db: Session = Depends(get_db)):
    try:
        return await service.post_slot_bookings(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/slot_bookings/id/')
async def delete_slot_bookings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_slot_bookings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/study_slots/id/')
async def get_study_slots_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_study_slots_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/slot_bookings/id/')
async def put_slot_bookings_id(raw_data: schemas.PutSlotBookingsId, db: Session = Depends(get_db)):
    try:
        return await service.put_slot_bookings_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/inventory/id/')
async def put_inventory_id(raw_data: schemas.PutInventoryId, db: Session = Depends(get_db)):
    try:
        return await service.put_inventory_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/books/id/')
async def put_books_id(raw_data: schemas.PutBooksId, db: Session = Depends(get_db)):
    try:
        return await service.put_books_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

