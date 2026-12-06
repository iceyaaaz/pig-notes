from datetime import datetime

from sqlalchemy import ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Pen(Base):
    __tablename__ = 'pen'
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(20),unique=True)
    pig_count: Mapped[int] = mapped_column(default=0)
    feeds: Mapped[list['FeedRecord']] = relationship(
        back_populates = 'pen',cascade = 'all,delete-orphan')

class FeedRecord(Base):
    __tablename__ = 'feed-record'
    id: Mapped[int] = mapped_column(primary_key=True)
    pen_id: Mapped[int] = mapped_column(ForeignKey('pen.id'))
    feed_kg: Mapped[float]
    fed_at: Mapped[datetime] = mapped_column(server_default=func.now())
    pen: Mapped['Pen'] = relationship(back_populates='feeds')