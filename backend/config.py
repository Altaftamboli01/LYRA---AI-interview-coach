# DB_HOST = "localhost"
# DB_USER = "root"
# DB_PASSWORD = "altaftamboli@2005"
# DB_NAME = "ai_interview_coach"

# SECRET_KEY = "ai_interview_secret_key"


import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("mysql-3f97a26-lyra-ai-interview-coach.f.aivencloud.com")
DB_USER = os.getenv("avnadmin")
DB_PASSWORD = os.getenv("AVNS_cIPjWhHL4gDCIG13c9z")
DB_NAME = os.getenv("defaultdb")

SECRET_KEY = os.getenv("859a1158b403ac2358123093c86c61d62914702fda58c7b7b3ca9e8fd4f96522")

GOOGLE_CLIENT_ID = os.getenv("582517524272-fs1i6nf52c6gd3osr9t31dkecqnf7056.apps.googleusercontent.com")
GOOGLE_CLIENT_SECRET = os.getenv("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")
