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

@router.get('/parking_lots/')
async def get_parking_lots(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_lots(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_lots/')
async def post_parking_lots(raw_data: schemas.PostParkingLots, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_lots(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_lots/lot_id/')
async def delete_parking_lots_lot_id(lot_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_lots_lot_id(db, lot_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_lots/lot_id/')
async def get_parking_lots_lot_id(lot_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_lots_lot_id(db, lot_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_spaces/space_id/')
async def delete_parking_spaces_space_id(space_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_spaces_space_id(db, space_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_lots/lot_id/')
async def put_parking_lots_lot_id(raw_data: schemas.PutParkingLotsLotId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_lots_lot_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_spaces/space_id/')
async def put_parking_spaces_space_id(raw_data: schemas.PutParkingSpacesSpaceId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_spaces_space_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_spaces/')
async def get_parking_spaces(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_spaces(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_spaces/space_id/')
async def get_parking_spaces_space_id(space_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_spaces_space_id(db, space_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_spaces/')
async def post_parking_spaces(raw_data: schemas.PostParkingSpaces, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_spaces(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/')
async def get_vehicles(db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/vehicle_id/')
async def get_vehicles_vehicle_id(vehicle_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles_vehicle_id(db, vehicle_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vehicles/')
async def post_vehicles(raw_data: schemas.PostVehicles, db: Session = Depends(get_db)):
    try:
        return await service.post_vehicles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vehicles/vehicle_id/')
async def put_vehicles_vehicle_id(raw_data: schemas.PutVehiclesVehicleId, db: Session = Depends(get_db)):
    try:
        return await service.put_vehicles_vehicle_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_records/')
async def get_parking_records(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_records(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vehicles/vehicle_id/')
async def delete_vehicles_vehicle_id(vehicle_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vehicles_vehicle_id(db, vehicle_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_records/')
async def post_parking_records(raw_data: schemas.PostParkingRecords, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_records(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_records/record_id/')
async def get_parking_records_record_id(record_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_records_record_id(db, record_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_records/record_id/')
async def put_parking_records_record_id(raw_data: schemas.PutParkingRecordsRecordId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_records_record_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_records/record_id/')
async def delete_parking_records_record_id(record_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_records_record_id(db, record_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

