import os
from dotenv import load_dotenv

load_dotenv()

# Centralized AI Configuration
DEFAULT_MODEL = "gemini-2.0-flash"
DEFAULT_TEMPERATURE = 0

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SHODAN_API_KEY = os.getenv("SHODAN_API_KEY")
ZAP_API_KEY = os.getenv("ZAP_API_KEY")

# Security Scope
AUTHORIZED_DOMAINS = os.getenv("AUTHORIZED_DOMAINS", "localhost,127.0.0.1").split(",")
