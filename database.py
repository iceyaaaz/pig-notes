from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


DATABASE_URL = 'sqlite:///./pig.db'
connect_args = {'check_same_thread':False} if DATABASE_URL.startswith('sqlite') else {}

engine = create_engine(DATABASE_URL,echo=True,connect_args=connect_args)
SessionLocal = sessionmaker(bind = engine,autoflush = False)

class Base(DeclarativeBase):
    pass