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


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    name: str = raw_data.name
    address: str = raw_data.address

    record_to_be_added = {"name": name, "address": address}
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def delete_parking_lots_lot_id(db: Session, lot_id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.lot_id == lot_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_parking_lots_lot_id(db: Session, lot_id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.lot_id == lot_id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def delete_parking_spaces_space_id(db: Session, space_id: int):

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.space_id == space_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spaces_deleted = record_to_delete.to_dict()
    else:
        parking_spaces_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spaces_deleted": parking_spaces_deleted},
    }
    return res


async def put_parking_lots_lot_id(db: Session, raw_data: schemas.PutParkingLotsLotId):
    lot_id: int = raw_data.lot_id
    name: str = raw_data.name
    address: str = raw_data.address

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.lot_id == lot_id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {"name": name, "lot_id": lot_id, "address": address}.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def put_parking_spaces_space_id(
    db: Session, raw_data: schemas.PutParkingSpacesSpaceId
):
    space_id: int = raw_data.space_id
    lot_id: int = raw_data.lot_id
    space_number: str = raw_data.space_number
    is_occupied: int = raw_data.is_occupied

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.space_id == space_id))
    parking_spaces_edited_record = query.first()

    if parking_spaces_edited_record:
        for key, value in {
            "lot_id": lot_id,
            "space_id": space_id,
            "is_occupied": is_occupied,
            "space_number": space_number,
        }.items():
            setattr(parking_spaces_edited_record, key, value)

        db.commit()
        db.refresh(parking_spaces_edited_record)

        parking_spaces_edited_record = (
            parking_spaces_edited_record.to_dict()
            if hasattr(parking_spaces_edited_record, "to_dict")
            else vars(parking_spaces_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spaces_edited_record": parking_spaces_edited_record},
    }
    return res


async def get_parking_spaces(db: Session):

    query = db.query(models.ParkingSpaces)

    parking_spaces_all = query.all()
    parking_spaces_all = (
        [new_data.to_dict() for new_data in parking_spaces_all]
        if parking_spaces_all
        else parking_spaces_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spaces_all": parking_spaces_all},
    }
    return res


async def get_parking_spaces_space_id(db: Session, space_id: int):

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.space_id == space_id))

    parking_spaces_one = query.first()

    parking_spaces_one = (
        (
            parking_spaces_one.to_dict()
            if hasattr(parking_spaces_one, "to_dict")
            else vars(parking_spaces_one)
        )
        if parking_spaces_one
        else parking_spaces_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spaces_one": parking_spaces_one},
    }
    return res


async def post_parking_spaces(db: Session, raw_data: schemas.PostParkingSpaces):
    lot_id: int = raw_data.lot_id
    space_number: str = raw_data.space_number
    is_occupied: int = raw_data.is_occupied

    record_to_be_added = {
        "lot_id": lot_id,
        "is_occupied": is_occupied,
        "space_number": space_number,
    }
    new_parking_spaces = models.ParkingSpaces(**record_to_be_added)
    db.add(new_parking_spaces)
    db.commit()
    db.refresh(new_parking_spaces)
    parking_spaces_inserted_record = new_parking_spaces.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spaces_inserted_record": parking_spaces_inserted_record},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def get_vehicles_vehicle_id(db: Session, vehicle_id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.vehicle_id == vehicle_id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    license_plate: str = raw_data.license_plate

    record_to_be_added = {"license_plate": license_plate}
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_vehicle_id(db: Session, raw_data: schemas.PutVehiclesVehicleId):
    vehicle_id: int = raw_data.vehicle_id
    license_plate: str = raw_data.license_plate

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.vehicle_id == vehicle_id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "vehicle_id": vehicle_id,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def get_parking_records(db: Session):

    query = db.query(models.ParkingRecords)

    parking_records_all = query.all()
    parking_records_all = (
        [new_data.to_dict() for new_data in parking_records_all]
        if parking_records_all
        else parking_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_all": parking_records_all},
    }
    return res


async def delete_vehicles_vehicle_id(db: Session, vehicle_id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.vehicle_id == vehicle_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_parking_records(db: Session, raw_data: schemas.PostParkingRecords):
    vehicle_id: int = raw_data.vehicle_id
    space_id: int = raw_data.space_id
    arrival_time: str = raw_data.arrival_time
    departure_time: str = raw_data.departure_time

    record_to_be_added = {
        "space_id": space_id,
        "vehicle_id": vehicle_id,
        "arrival_time": arrival_time,
        "departure_time": departure_time,
    }
    new_parking_records = models.ParkingRecords(**record_to_be_added)
    db.add(new_parking_records)
    db.commit()
    db.refresh(new_parking_records)
    parking_records_inserted_record = new_parking_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_inserted_record": parking_records_inserted_record},
    }
    return res


async def get_parking_records_record_id(db: Session, record_id: int):

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.record_id == record_id))

    parking_records_one = query.first()

    parking_records_one = (
        (
            parking_records_one.to_dict()
            if hasattr(parking_records_one, "to_dict")
            else vars(parking_records_one)
        )
        if parking_records_one
        else parking_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_one": parking_records_one},
    }
    return res


async def put_parking_records_record_id(
    db: Session, raw_data: schemas.PutParkingRecordsRecordId
):
    record_id: int = raw_data.record_id
    vehicle_id: int = raw_data.vehicle_id
    space_id: int = raw_data.space_id
    arrival_time: str = raw_data.arrival_time
    departure_time: str = raw_data.departure_time

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.record_id == record_id))
    parking_records_edited_record = query.first()

    if parking_records_edited_record:
        for key, value in {
            "space_id": space_id,
            "record_id": record_id,
            "vehicle_id": vehicle_id,
            "arrival_time": arrival_time,
            "departure_time": departure_time,
        }.items():
            setattr(parking_records_edited_record, key, value)

        db.commit()
        db.refresh(parking_records_edited_record)

        parking_records_edited_record = (
            parking_records_edited_record.to_dict()
            if hasattr(parking_records_edited_record, "to_dict")
            else vars(parking_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_edited_record": parking_records_edited_record},
    }
    return res


async def delete_parking_records_record_id(db: Session, record_id: int):

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.record_id == record_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_records_deleted = record_to_delete.to_dict()
    else:
        parking_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_deleted": parking_records_deleted},
    }
    return res
