from sqlalchemy import create_engine

DATABASE_URL = "postgresql://admin:admin@postgres:5432/customerdb"

engine = create_engine(DATABASE_URL)
