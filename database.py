from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import URL,create_engine

url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="root",
    host="localhost",
    port=3307,
    database="fastapi",
)
print(url)
engine = create_engine(url)
SessionLocal = sessionmaker(bind=engine)
