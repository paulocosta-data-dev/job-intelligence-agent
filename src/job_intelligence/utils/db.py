import duckdb
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return duckdb.connect(os.getenv("DB_PATH"))