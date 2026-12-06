from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from deps import get_db, get_pen_or_404
import models
import schemas


router = APIRouter(prefix = '/pens',tags = ['栏舍'])
@router.post('',response_model=schemas.PenOut,status_code=201)
def create_pen(data: schemas.PenCreate,db:Session = Depends(get_db)):
    if db.scalar(select(models.Pen).where(models.Pen.name == data.name)):
        raise HTTPException(status_code=409,detail='栏舍已存在')
    pen = models.Pen(**data.model_dump())
    db.add(pen)
    db.commit()
    db.refresh(pen)
    return pen

@router.get('',response_model=list[schemas.PenOut])
def list_pens(
    skip:int = Query(0,ge=0),
    limit:int = Query(20,ge=1,le=100),
    db:Session = Depends(get_db)):

    return db.scalars(select(models.Pen).offset(skip).limit(limit)).all()

@router.get('/{pen_id}',response_model=schemas.PenOut)
def get_pen(pen: models.Pen = Depends(get_pen_or_404)):
    # pen_id:int ,
    # db:Session = Depends(get_db)):
    # pen = db.get(models.Pen,pen_id)
    # if not pen:
    #     raise HTTPException(status_code=404,detail='栏舍不存在')
    return pen