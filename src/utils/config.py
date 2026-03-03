import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    HTTP_TIMEOUT = int(os.getenv("HTTP_TIMEOUT", 30))
    USER_AGENT = os.getenv("USER_AGENT", "Mozilla/5.0")
    
    @staticmethod
    def get(key: str, default: any = None) -> any:
        return os.getenv(key, default)
