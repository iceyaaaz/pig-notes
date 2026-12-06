from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from deps import get_db, get_pen_or_404
import models
import schemas


router = APIRouter(prefix='/pens/{pen_id}',tags=['饲喂记录'])

@router.post('/feeds',response_model=schemas.FeedOut,status_code=201)
def add_feed(data: schemas.FeedCreate,pen:models.Pen = Depends(get_pen_or_404),
             db: Session = Depends(get_db)):
    rec = models.FeedRecord(pen_id = pen.id,**data.model_dump())
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec

@router.get('/feeds',response_model=list[schemas.FeedOut])
def list_feeds(pen:models.Pen = Depends(get_pen_or_404),db: Session = Depends(get_db)):
    q = (select(models.FeedRecord)
    .where(models.FeedRecord.pen_id == pen.id)
    .order_by(models.FeedRecord.fed_at.desc()))
    return db.scalars(q).all()

@router.get('/stats')
def stats(pen: models.Pen = Depends(get_pen_or_404),db: Session = Depends(get_db)):
    total,n = db.execute(
        select(func.coalesce(func.sum(models.FeedRecord.feed_kg),0),func.count())
        .where(models.FeedRecord.pen_id == pen.id)
    ).one()
    return {
        'pen': pen.name,
        'records': n,
        'total_kg':total,
        'avg_kg_per_pig': round(total / pen.pig_count,2) if pen.pig_count else None,
}

    
    