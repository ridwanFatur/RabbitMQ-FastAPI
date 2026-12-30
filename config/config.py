
import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    APP_NAME: str = "Example"
    APP_VERSION: str = "1.0.1"
    ENV: str = "local"
    BODY_LIMIT: int = 12000
    DEBUG: bool = True
    APP_HOST: str = "localhost"
    APP_PORT: int = 3002
    LOG_LEVEL: str = "info"
    SWAGGER_ENABLED: bool = True

    RABBITMQ_HOST: str = "localhost"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USERNAME: str = "guest"
    RABBITMQ_PASSWORD: str = "guest"
    RABBITMQ_EXCHANGE_NAME: str = "message_exchange"
    RABBITMQ_EXCHANGE_TYPE: str = "fanout"
    RABBITMQ_QUEUE: str = "message_queue"
    RABBITMQ_ROUTING_KEY: str = "0"
    RABBITMQ_CONNECTION_ATTEMPTS: int = 0
    RABBITMQ_RETRY_DELAY: int = 0

    MICROSERVICE_CLIENT_TIMEOUT: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


class DevelopmentConfig(Config):
    ENV: str = "dev"


class LocalConfig(Config):
    ENV: str = "local"


class ProductionConfig(Config):
    ENV: str = "prod"


def get_config():
    env = os.getenv("ENV", "local").lower()

    config_type = {
        "dev": DevelopmentConfig,
        "local": LocalConfig,
        "prod": ProductionConfig,
    }

    return config_type[env]()


config: Config = get_config()
