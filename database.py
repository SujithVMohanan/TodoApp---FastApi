from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLALCHEMY_DATABASE_URL = "sqlite:///todo1.db"
# engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
#
# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:root@localhost/todo-app"
# engine = create_engine(SQLALCHEMY_DATABASE_URL)


SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:1234@localhost:3306/todo-app1"
engine = create_engine(SQLALCHEMY_DATABASE_URL)



inspector = inspect(engine)
print(inspector.get_table_names())
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()