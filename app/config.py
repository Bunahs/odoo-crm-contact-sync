import os
from dotenv import load_dotenv

# Đọc biến môi trường từ file .env ở thư mục gốc project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_FILE)


class Config:
    ODOO_URL = os.getenv("ODOO_URL", "http://localhost:8070")
    ODOO_DB = os.getenv("ODOO_DB", "")
    ODOO_USERNAME = os.getenv("ODOO_USERNAME", "")
    ODOO_PASSWORD = os.getenv("ODOO_PASSWORD", "")


config = Config()
