import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    LLM_API_KEY = os.getenv("LLM_API_KEY", "sk-5f09a99aa8c34324a0180d97f4d0ace2")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.deepseek.com")
    LLM_MODEL = os.getenv("LLM_MODEL", "deepseek-v4-pro")

    PROMETHEUS_URL = os.getenv("PROMETHEUS_URL", "http://localhost:44353")
    KUBE_CONFIG_PATH = os.getenv("KUBE_CONFIG_PATH", "~/.kube/config")

config = Config()