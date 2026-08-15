import sys
from flask import Blueprint, request, jsonify, session
from utils.decorators import login_required_api
from database.supabase_client import get_supabase_client
from database.repositories.complaint_repository import ComplaintRepository
from services.import_service import ImportService

complaint_bp = Blueprint("complaint_api", __name__, url_prefix="/api")

@complaint_bp.route("/complaints/validate-csv", methods=["POST"])
@login_required_api
def api_validate_csv():
    """
    Endpoint to upload and validate a complaints CSV file.
    Returns a structured validation preview report.
    """
    if "file" not in request.files:
        return jsonify({"success": False, "message": "No file uploaded"}), 400
        
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"success": False, "message": "Empty filename selected"}), 400
        
    if not file.filename.endswith(".csv"):
        return jsonify({"success": False, "message": "Only CSV files are supported"}), 400

    access_token = session.get("access_token")
    try:
        # Create client authenticated as the current user
        client = get_supabase_client(access_token)
        report = ImportService.validate_csv(file, client)
        return jsonify(report)
    except Exception as e:
        print(f"Error validating CSV: {e}", file=sys.stderr)
        return jsonify({"success": False, "message": f"Server error: {str(e)}"}), 500


@complaint_bp.route("/complaints/import", methods=["POST"])
@login_required_api
def api_import_complaints():
    """
    Endpoint to confirm and batch-insert validated complaints.
    Performs secure revalidation of the records on the backend.
    """
    data = request.get_json()
    if not data or "records" not in data:
        return jsonify({"success": False, "message": "No records supplied for import"}), 400

    records = data["records"]
    access_token = session.get("access_token")
    try:
        client = get_supabase_client(access_token)
        result = ImportService.import_records(client, records)
        if result.get("success"):
            return jsonify(result), 200
        else:
            return jsonify(result), 500
    except Exception as e:
        print(f"Error importing complaints: {e}", file=sys.stderr)
        return jsonify({"success": False, "message": f"Server error: {str(e)}"}), 500


@complaint_bp.route("/complaints/stats", methods=["GET"])
@login_required_api
def api_get_stats():
    """
    Endpoint to retrieve overall database metrics for complaints.
    """
    access_token = session.get("access_token")
    try:
        client = get_supabase_client(access_token)
        repo = ComplaintRepository(client)
        stats = repo.get_statistics()
        return jsonify({"success": True, "stats": stats})
    except Exception as e:
        print(f"Error fetching stats: {e}", file=sys.stderr)
        return jsonify({"success": False, "message": f"Server error: {str(e)}"}), 500


@complaint_bp.route("/complaints/activity", methods=["GET"])
@login_required_api
def api_get_activity():
    """
    Endpoint to retrieve recent ingestion batch activity logs.
    """
    access_token = session.get("access_token")
    try:
        client = get_supabase_client(access_token)
        repo = ComplaintRepository(client)
        activity = repo.get_recent_activity()
        return jsonify({"success": True, "activity": activity})
    except Exception as e:
        print(f"Error fetching activity: {e}", file=sys.stderr)
        return jsonify({"success": False, "message": f"Server error: {str(e)}"}), 500
