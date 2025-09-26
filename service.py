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


async def get_records_id(db: Session, id: int):

    query = db.query(models.Records)
    query = query.filter(and_(models.Records.id == id))

    records_one = query.first()

    records_one = (
        (
            records_one.to_dict()
            if hasattr(records_one, "to_dict")
            else vars(records_one)
        )
        if records_one
        else records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"records_one": records_one},
    }
    return res


async def put_records_id(db: Session, raw_data: schemas.PutRecordsId):
    id: int = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    date: datetime.date = raw_data.date

    query = db.query(models.Records)
    query = query.filter(and_(models.Records.id == id))
    records_edited_record = query.first()

    if records_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "name": name,
            "email": email,
        }.items():
            setattr(records_edited_record, key, value)

        db.commit()
        db.refresh(records_edited_record)

        records_edited_record = (
            records_edited_record.to_dict()
            if hasattr(records_edited_record, "to_dict")
            else vars(records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"records_edited_record": records_edited_record},
    }
    return res


async def delete_records_id(db: Session, id: int):

    query = db.query(models.Records)
    query = query.filter(and_(models.Records.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        records_deleted = record_to_delete.to_dict()
    else:
        records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"records_deleted": records_deleted},
    }
    return res


async def get_records(db: Session):

    query = db.query(models.Records)

    records_all = query.all()
    records_all = (
        [new_data.to_dict() for new_data in records_all] if records_all else records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"records_all": records_all},
    }
    return res


async def post_records(db: Session, raw_data: schemas.PostRecords):
    name: str = raw_data.name
    email: str = raw_data.email
    date: str = raw_data.date

    record_to_be_added = {"date": date, "name": name, "email": email}
    new_records = models.Records(**record_to_be_added)
    db.add(new_records)
    db.commit()
    db.refresh(new_records)
    records_inserted_record = new_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"records_inserted_record": records_inserted_record},
    }
    return res
