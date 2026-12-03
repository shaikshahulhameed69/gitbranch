import os
import sys
from dotenv import load_dotenv

# Load variables from the .env file into the system environment
load_dotenv()

class Config:
    APP_ENV = os.getenv("APP_ENV", "production")
    DATABASE_URL = os.getenv("DATABASE_URL")
    API_KEY = os.getenv("API_KEY")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    @classmethod
    def validate(cls):
        # Fail fast if critical secrets are missing
        missing = [key for key in ["DATABASE_URL", "API_KEY"] if not getattr(cls, key)]
        if missing:
            print(f"CRITICAL ERROR: Missing required environment variables: {', '.join(missing)}")
            sys.exit(1)

# Validate configuration before starting the app
Config.validate()

def connect_to_service():
    print(f"Running in [{Config.APP_ENV}] mode (Debug={Config.DEBUG})")
    print(f"Connecting to database...")
    # Never print the actual API_KEY or DATABASE_URL in real logs!
    print("Successfully authenticated with API key.")

if __name__ == "__main__":
    connect_to_service()
