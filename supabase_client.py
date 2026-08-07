import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv(override=True)

supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

if supabase_url is None or supabase_key is None:
    raise ValueError("Supabase environment variables are missing")

supabase = create_client(supabase_url, supabase_key)