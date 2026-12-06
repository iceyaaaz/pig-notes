from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PenCreate(BaseModel):
    name: str = Field(min_length=1,max_length=20)
    pig_count:int  = Field(ge=0,default=0)

class PenOut(BaseModel):
    model_config = ConfigDict(from_attributes = True)#允许直接从ORM读对象
    id: int
    name:str
    pig_count: int

class FeedCreate(BaseModel):
    feed_kg: float = Field(gt=0)

class FeedOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    pen_id:int
    feed_kg:float
    fed_at:datetime