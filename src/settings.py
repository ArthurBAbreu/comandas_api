from dotenv import load_dotenv, find_dotenv
import os
load_dotenv(find_dotenv())

HOST = os.getenv("HOST", "0.0.0.0")
PORT = os.getenv("PORT", "8000")
RELOAD = os.getenv("RELOAD", "True") == "True"