
import os
from dotenv import load_dotenv

load_dotenv()

# Gemini Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

# Project Configuration
PROJECT_NAME = "Multi-Agent AI Software Development System"

# Agent Configuration
MAX_RETRIES = 3
MAX_REVIEW_CYCLES = 2

# Workspace Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

WORKSPACE_DIR = os.path.join(BASE_DIR, "workspace")
GENERATED_CODE_DIR = os.path.join(WORKSPACE_DIR, "generated_code")
TEST_RESULTS_DIR = os.path.join(WORKSPACE_DIR, "test_results")

# Create workspace directories automatically
os.makedirs(GENERATED_CODE_DIR, exist_ok=True)
os.makedirs(TEST_RESULTS_DIR, exist_ok=True)
