from contextlib import asynccontextmanager
import time

from fastapi import FastAPI, Request

import models
from database import Base,engine
from routers import pens
from routers import feeds


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield
    

app = FastAPI(title = '饲养记录本',lifespan=lifespan)
app.include_router(pens.router)

app.include_router(feeds.router)

@app.middleware('http')
async def timing(request: Request,call_next):
    print('-->中间件：请求进来',request.method,request.url.path)
    start = time.perf_counter()
    response = await call_next(request)
    ms = (time.perf_counter() - start) * 1000
    response.headers['X-Process-Time-ms'] = f'{ms:.1f}'
    print('<-- 中间件：响应出去',response.status_code,f'{ms:.1f}ms')
    return response
    





























# from fastapi import Depends, FastAPI,HTTPException,Query
# from pydantic import BaseModel,Field
# from sqlalchemy import select
# from sqlalchemy.orm import Session

# from database import Base, engine #SessionLocal不再需要，改为deps导入方式
# from deps import get_db
# import models

# app = FastAPI(title='饲养记录本')
# Base.metadata.create_all(engine)

# # def get_db():
# #     db = SessionLocal()
# #     try:
# #         yield db
# #     finally:
# #         db.close()


# class PenCreate(BaseModel):
#     name: str = Field(min_length=1,max_length=20)
#     pig_count: int = Field(ge=0,default=0)

# @app.post('/pens',status_code=201)
# def create_pen(data: PenCreate,db = Depends(get_db)):
#     pen = models.Pen(**data.model_dump())
#     db.add(pen)
#     db.commit()
#     db.refresh(pen)
#     return pen

# @app.get('/pens/{pen_id}')
# def get_pen(pen_id: int,verbose: bool = False,db : Session = Depends(get_db)):
#     pen = db.get(models.Pen,pen_id)
#     if pen is None:
#         raise HTTPException(status_code=404,detail='栏舍不存在')
#     if verbose:
#         return {
#             'id':pen.id,'name':pen.name,
#             'pig_count':pen.pig_count,'note':'这是详细信息'
#         }
#     return pen

# @app.get('/pens')
# def list_pen(min_count: int = Query(0,ge=0),db: Session = Depends(get_db)):
#     stmt = select(models.Pen).where(models.Pen.pig_count >= min_count)
#     return db.scalars(stmt).all()