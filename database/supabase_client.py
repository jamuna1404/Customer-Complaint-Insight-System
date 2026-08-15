import os
from dotenv import load_dotenv
from supabase import create_client

# Load environment variables
load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_ANON_KEY = os.environ.get("SUPABASE_ANON_KEY")

def get_supabase_client(access_token=None):
    """
    Initializes and returns a Supabase client.
    If an access token is provided, configures the postgrest client to authenticate with the user's JWT.
    """
    if not SUPABASE_URL or not SUPABASE_ANON_KEY:
        raise ValueError("Supabase URL and Anon Key must be configured in environment variables.")
    
    client = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)
    if access_token:
        # Set bearer token for Postgrest request headers to satisfy RLS policies
        client.postgrest.auth(access_token)
    return client
