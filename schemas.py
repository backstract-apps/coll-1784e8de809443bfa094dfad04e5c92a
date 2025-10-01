from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSpaces(BaseModel):
    lot_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None


class ReadParkingSpaces(BaseModel):
    lot_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    license_plate: Optional[str]=None


class ReadVehicles(BaseModel):
    license_plate: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    vehicle_id: Optional[int]=None
    space_id: Optional[int]=None
    arrival_time: Optional[Any]=None
    departure_time: Optional[Any]=None


class ReadParkingRecords(BaseModel):
    vehicle_id: Optional[int]=None
    space_id: Optional[int]=None
    arrival_time: Optional[Any]=None
    departure_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PostParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsLotId(BaseModel):
    lot_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpacesSpaceId(BaseModel):
    space_id: Optional[int]=None
    lot_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None

    class Config:
        from_attributes = True



class PostParkingSpaces(BaseModel):
    lot_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    license_plate: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesVehicleId(BaseModel):
    vehicle_id: Optional[int]=None
    license_plate: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingRecords(BaseModel):
    vehicle_id: Optional[int]=None
    space_id: Optional[int]=None
    arrival_time: Optional[str]=None
    departure_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingRecordsRecordId(BaseModel):
    record_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    space_id: Optional[int]=None
    arrival_time: Optional[str]=None
    departure_time: Optional[str]=None

    class Config:
        from_attributes = True

