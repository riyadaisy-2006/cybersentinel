import os

class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "cybersentinel-secret-key"
    )

    DATABASE_PATH = "database/security.db"

    DEBUG = True