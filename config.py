from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings using Pydantic for validation."""
    
    # OpenAI Configuration
    openai_api_key: Optional[str] = None
    
    # Oura Ring Configuration
    oura_token: Optional[str] = None
    
    # Flask Configuration
    flask_env: str = "development"
    flask_debug: bool = True
    secret_key: str = "your-secret-key-change-in-production"
    
    # Database Configuration
    chroma_persist_directory: str = "./chroma_db"
    
    # File Upload Configuration
    upload_folder: str = "./uploads"
    max_content_length: int = 16 * 1024 * 1024  # 16MB
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings() 