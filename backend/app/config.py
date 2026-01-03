import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH)

DATABASE_URL = os.getenv("DATABASE_URL")
SUPABASE_JWKS_URL = os.getenv("SUPABASE_JWKS_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set")

if not SUPABASE_JWKS_URL:
    raise RuntimeError("SUPABASE_JWKS_URL is not set")
