import os
from pathlib import Path

password = Path("/run/secrets/db_password").read_text().strip()

print("Environment:", os.getenv("APP_ENV"))
print("Database host:", os.getenv("DB_HOST"))
print("Password configured:", bool(password))