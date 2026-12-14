from sqlalchemy import Column, Integer, MetaData, String, Table, create_engine


engine = create_engine(
    "sqlite:///./students.db",
    connect_args={"check_same_thread": False},
)
metadata = MetaData()
students = Table(
    "students",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("name", String(100), nullable=False),
    Column("age", Integer, nullable=False),
    Column("email", String(255), nullable=False, unique=True),
)

metadata.create_all(engine)
