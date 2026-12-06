from sqlalchemy import  select

from database import Base, SessionLocal,engine
import models



Base.metadata.create_all(engine)

with SessionLocal() as s:
    s.add(models.Pen(name = 'A1',pig_count = 20))
    s.commit()
    pens = s.scalars(select(models.Pen)).all()
    print(pens[0].name,pens[0].pig_count)