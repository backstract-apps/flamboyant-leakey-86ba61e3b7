

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-559b6d718d204492b3c8008a20831d8d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NTkxNzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZGQ5LWFiMDEtNzRhMy04OTE0LWY2MjM1NWQwM2I5MSJdfSwicnciOnsibnMiOlsiMDE5ZDNkZDktYWIwMS03NGEzLTg5MTQtZjYyMzU1ZDAzYjkxIl19fSwicmlkIjoiNDY5N2RjMWQtODNjNS00MWNmLThhNjQtOTJjOTNiNmQzNjIzIn0.fwOo7dsM5RQhGb_41XFVK5NNMmCD4LxWaldrMHnIGrAGlqqgHugxpjo9Qxc86ZAzUEig20Y1xmBy1fnARug7DA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

