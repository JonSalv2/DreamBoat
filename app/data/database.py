import os
from dotenv import load_dotenv
from sqlmodel import Session, create_engine


load_dotenv() # Reads .env file and loads its values into os.environ — return value is a boolean and can be ignored

db_url = os.getenv("DATABASE_URL") # Retrieves DATABASE_URL from os.environ — returns None if the key is missing

# Fail loudly if DATABASE_URL is missing rather than letting a None value cause a cryptic error later
if db_url is None: 
    raise ValueError("Database URL does not exist")

# Creates the database engine — echo=True logs all SQL statements to the terminal, disable in production
engine = create_engine(db_url, echo=True) 

# Yields a database session to the caller and guarantees it is closed when the caller is done, even if an error occurs
def get_session():
    with Session(engine) as session:
        yield session

