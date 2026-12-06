from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
import models


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_pen_or_404(
        pen_id: int,
        db:Session = Depends(get_db)) -> models.Pen:
        pen = db.get(models.Pen,pen_id)
        if not pen:
             raise HTTPException(status_code=404,detail='栏舍不存在')
        return pen