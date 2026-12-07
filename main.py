import os
from pathlib import Path

from fastapi import FastAPI


def load_env_file(path: Path) -> None:
    """Load KEY=VALUE lines from .env into os.environ (real env vars win).

    On the AMI this file is written from SSM Parameter Store during the image build.
    """
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file(Path(__file__).resolve().parent / ".env")

app = FastAPI(
    title="EC2 FastAPI Test",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "FastAPI is running on EC2 AMI.... build with updated code 2",
        # Test values from .env (SSM /<env>-ec2-img-builder/fastapi/env)
        "app_env": os.getenv("APP_ENV", "not set"),
        "app_message": os.getenv("APP_MESSAGE", "not set"),
        "env_source": os.getenv("ENV_SOURCE", "not set"),
    }

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": "Pratik",
        "status": "active"
    }
