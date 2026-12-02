import os
import sys

# Ensure 'backend credihire' and its bundled 'engine_rules' are on sys.path
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
backend_dir = os.path.join(root_dir, "backend credihire")

if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# Configure Vercel Serverless runtime defaults before initializing Settings
if os.environ.get("VERCEL"):
    os.environ.setdefault("AUTH_DATABASE_PATH", "/tmp/credihire-auth.sqlite3")
    os.environ.setdefault("RULE_ENGINE_FACTORY", "app.intelligence.karan_adapter:create_engine")

    origins = [
        "https://credihire-three.vercel.app",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
    vercel_url = os.environ.get("VERCEL_URL", "").strip()
    if vercel_url:
        host = vercel_url.removeprefix("https://").removeprefix("http://").rstrip("/")
        if host:
            origins.append(f"https://{host}")
    os.environ.setdefault("CORS_ORIGINS", ",".join(dict.fromkeys(origins)))

    vite_google_id = os.environ.get("VITE_GOOGLE_CLIENT_ID", "").strip()
    if vite_google_id:
        os.environ.setdefault("GOOGLE_CLIENT_ID", vite_google_id)

from app.main import create_app

app = create_app()
