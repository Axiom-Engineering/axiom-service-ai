from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_env: str = "production"
    model_provider: str = "ollama"
    model_name: str = "llama2"

    class Config:
        env_file = ".env"

settings = Settings()
