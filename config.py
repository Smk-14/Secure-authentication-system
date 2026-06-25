class Config:
    # Flask secret key
    SECRET_KEY = "my-secret-key"

    # JWT secret key
    JWT_SECRET = "my-jwt-secret-key"

    # SQLite database
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"

    # Disable SQLAlchemy event notifications
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    