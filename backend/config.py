# backend/config.py
"""
Configuration Module

Centralized location for all environment variables and application settings.
Loads .env file and validates required credentials at startup.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Core API credentials
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
REDIS_URL = os.getenv("REDIS_URL")

# Fail fast if critical credentials are missing
if not GROQ_API_KEY or not REDIS_URL:
    raise ValueError(
        "Missing GROQ_API_KEY or REDIS_URL in .env file. "
        "Please create a .env file with both values."
    )