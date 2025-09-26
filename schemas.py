from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Records(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[datetime.date]=None


class ReadRecords(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PutRecordsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecords(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    date: Optional[str]=None

    class Config:
        from_attributes = True

