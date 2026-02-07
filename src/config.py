import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")

DATABASE = {
    "type": "sqlite",   # Local substitute for RDS
    "name": "healthcare_supply.db"
}

LOG_LEVEL = "INFO"
