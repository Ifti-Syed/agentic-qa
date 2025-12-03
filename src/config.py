import os
from dotenv import load_dotenv

load_dotenv()  # Load values from .env file if present

class Settings:
    APP_NAME: str = "Agentic QA Service"
    ENV: str = os.getenv("ENV", "development")

    # External API Keys
    # If DuckDuckGo or weather needed keys later, add here
    API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", 5))

    # Logging & Monitoring
    ENABLE_TRACE: bool = os.getenv("ENABLE_TRACE", "true").lower() == "true"

settings = Settings()
