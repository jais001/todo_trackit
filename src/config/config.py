import os
from dotenv import load_dotenv


load_dotenv()


class Config:
    """Config
    """
    SECRET_KEY = os.environ.get("SECRET_KEY", "dashboard_dev_secret")

    GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET")
    OAUTHLIB_INSECURE_TRANSPORT = "1"  # For dev only, allows http

    SQLALCHEMY_DATABASE_URI = 'sqlite:///todo.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
