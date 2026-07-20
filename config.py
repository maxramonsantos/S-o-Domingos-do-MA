import os


class Config:
    SECRET_KEY = os.environ.get("SESSION_SECRET", "dev-key-change-in-prod")
    DEBUG = False


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
