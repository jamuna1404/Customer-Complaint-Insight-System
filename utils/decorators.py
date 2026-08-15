import sys
from functools import wraps
from flask import session, jsonify
from database.supabase_client import get_supabase_client

def login_required_api(f):
    """
    Decorator to protect API routes.
    If the user has no session or an invalid access token, returns a 401 JSON response instead of a redirect.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        access_token = session.get("access_token")
        if not access_token:
            return jsonify({"success": False, "message": "Unauthorized. Please log in."}), 401
        
        # Verify access token against Supabase Auth
        try:
            supabase = get_supabase_client(access_token)
            supabase.auth.get_user(jwt=access_token)
        except Exception as e:
            print(f"API token verification failed: {e}", file=sys.stderr)
            session.clear()
            return jsonify({"success": False, "message": "Session expired or invalid. Please log in again."}), 401
            
        return f(*args, **kwargs)
    return decorated_function
