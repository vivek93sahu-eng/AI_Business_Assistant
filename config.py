
# Import the os module to access environment variables
import os
from pathlib import Path

# Import load_dotenv to read the .env file
from dotenv import load_dotenv
import streamlit as st

# Load environment variables from the project .env file or the virtual environment folder
load_dotenv()
load_dotenv(Path(__file__).resolve().parent / ".venv" / ".env")

# Read the Gemini API key from local environment variables or Streamlit secrets
GEMINI_API_KEY = (
    os.getenv("GEMINI_API_KEY")
    or st.secrets.get("GEMINI_API_KEY")
)

# Check whether the API key is available
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file."
    )
