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


async def post_students(db: Session, raw_data: schemas.PostStudents):
    student_id: int = raw_data.student_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "first_name": first_name,
        "student_id": student_id,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    insert_a_records = new_students.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"insert_a_records": insert_a_records},
    }
    return res
