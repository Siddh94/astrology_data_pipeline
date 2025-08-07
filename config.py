# config.py

import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Assign environment variables
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")
S3_BUCKET = os.getenv("S3_BUCKET")
REGION = os.getenv("AWS_REGION", "ap-south-1")
