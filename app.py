import os
import sys
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask application
app = Flask(__name__)

# Register blueprints
from routes.complaint_routes import complaint_bp
app.register_blueprint(complaint_bp)

# Configure secure Flask session signing
app.secret_key = os.environ.get("FLASK_SECRET_KEY")
if not app.secret_key:
    # Print a visible warning for the user
    print("WARNING: FLASK_SECRET_KEY environment variable is not set. Using a temporary insecure key.", file=sys.stderr)
    app.secret_key = "temporary-insecure-key-for-development"

# Retrieve Supabase configurations
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_ANON_KEY = os.environ.get("SUPABASE_ANON_KEY")

# Helper to verify if environment variables are populated with actual values
def is_supabase_configured():
    if not SUPABASE_URL or not SUPABASE_ANON_KEY:
        return False
    if "your-project-id" in SUPABASE_URL or "your-anon-key" in SUPABASE_ANON_KEY:
        return False
    return True

# Lazy imports to avoid crashing if supabase package has initialization issues before configurations are set
def get_supabase_client():
    if not is_supabase_configured():
        raise ValueError(
            "Supabase is not properly configured. Please make sure to create a .env file "
            "with valid SUPABASE_URL and SUPABASE_ANON_KEY values."
        )
    from supabase import create_client
    return create_client(SUPABASE_URL, SUPABASE_ANON_KEY)


def login_required(f):
    """Decorator to protect routes from unauthenticated access."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        access_token = session.get("access_token")
        if not access_token:
            return redirect(url_for("login"))
        
        # Verify the access token against the Supabase Auth server
        try:
            supabase = get_supabase_client()
            user_response = supabase.auth.get_user(jwt=access_token)
            # Token is valid, update session cache details
            session["user_id"] = user_response.user.id
            session["user_email"] = user_response.user.email
        except Exception as e:
            # Token verification failed (expired, invalid, or Supabase connection issue)
            print(f"Token verification failed: {e}", file=sys.stderr)
            session.clear()
            return redirect(url_for("login"))
            
        return f(*args, **kwargs)
    return decorated_function


@app.route("/")
def index():
    """Root route redirecting based on authentication state."""
    if "access_token" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET"])
def login():
    """Render the Login Page."""
    # Redirect authenticated users to the dashboard
    if "access_token" in session:
        return redirect(url_for("dashboard"))
    return render_template("login.html")


@app.route("/api/auth/login", methods=["POST"])
def api_login():
    """AJAX endpoint for user sign-in using Supabase."""
    data = request.get_json() or {}
    email = data.get("email", "").strip()
    password = data.get("password", "")

    # 1. Validation: Check for empty fields
    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Please fill in both email and password fields."
        }), 400

    # 2. Check: Verify Supabase is configured
    if not is_supabase_configured():
        return jsonify({
            "success": False,
            "message": "Backend Error: Supabase credentials are not configured in environment variables."
        }), 500

    # 3. Authenticate with Supabase
    try:
        supabase = get_supabase_client()
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        
        # Store Supabase session tokens and user info in Flask session
        session["access_token"] = response.session.access_token
        session["refresh_token"] = response.session.refresh_token
        session["user_id"] = response.user.id
        session["user_email"] = response.user.email
        
        return jsonify({
            "success": True,
            "redirect": url_for("dashboard")
        }), 200

    except Exception as e:
        # Extract error message cleanly from Supabase exception if possible
        error_msg = str(e)
        # AuthApiError often contains the API response message, let's catch it cleanly
        from supabase import AuthApiError
        if isinstance(e, AuthApiError):
            error_msg = e.message
            
        return jsonify({
            "success": False,
            "message": f"Login failed: {error_msg}"
        }), 401


@app.route("/dashboard", methods=["GET"])
@login_required
def dashboard():
    """Render the protected Dashboard placeholder."""
    return render_template("dashboard.html", user_email=session.get("user_email"))


@app.route("/data-management", methods=["GET"])
@login_required
def data_management():
    """Render the Data Management page."""
    return render_template("data_management.html", user_email=session.get("user_email"))



@app.route("/logout", methods=["GET", "POST"])
def logout():
    """Handle logout by clearing the local session."""
    # Attempt to sign out of Supabase to revoke server-side session (optional best practice)
    try:
        if is_supabase_configured() and "access_token" in session:
            # We instantiate a temporary client to sign out
            supabase = get_supabase_client()
            supabase.auth.sign_out()
    except Exception as e:
        print(f"Supabase sign_out error (non-blocking): {e}", file=sys.stderr)
        
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    # Check configurations at boot time
    if not is_supabase_configured():
        print("\n" + "="*80)
        print("IMPORTANT SYSTEM NOTICE:")
        print("Please configure your .env file with actual Supabase details to run fully.")
        print("Use the template in '.env.example' to create your '.env' file.")
        print("="*80 + "\n")
        
    # Start the local development server
    app.run(host="127.0.0.1", port=5000, debug=True)