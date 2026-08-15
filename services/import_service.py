import pandas as pd
import io
from database.repositories.business_unit_repository import BusinessUnitRepository
from database.repositories.complaint_repository import ComplaintRepository
from services.validation_service import ValidationService

class ImportService:
    @classmethod
    def validate_csv(cls, file_stream, client):
        """
        Parses the CSV, queries the database for active business units and duplicate candidates,
        runs validation, and returns a structured preview report.
        """
        try:
            # Read CSV and handle surrounding double-quotes wrapping entire lines if present
            raw_content = file_stream.read().decode('utf-8-sig')
            lines = raw_content.splitlines()
            cleaned_lines = []
            for line in lines:
                line_str = line.strip()
                if line_str.startswith('"') and line_str.endswith('"'):
                    line_str = line_str[1:-1]
                    line_str = line_str.replace('""', '"')
                cleaned_lines.append(line_str)
            cleaned_content = "\n".join(cleaned_lines)
            df = pd.read_csv(io.StringIO(cleaned_content))
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to parse CSV file: {str(e)}"
            }

        # Retrieve active business units from Supabase
        bu_repo = BusinessUnitRepository(client)
        try:
            business_units = bu_repo.get_all()
        except Exception as e:
            return {
                "success": False,
                "error": f"Database Error: Failed to fetch business units. ({str(e)})"
            }

        # Fetch potential duplicates within the date range of the CSV
        existing_db_complaints = []
        try:
            mapping, _ = ValidationService.map_headers(df.columns)
            if "complaint_date" in mapping:
                csv_date_col = mapping["complaint_date"]
                dates = pd.to_datetime(df[csv_date_col].dropna(), errors='coerce')
                valid_dates = dates[~dates.isna()]
                
                if not valid_dates.empty:
                    min_date = valid_dates.min().isoformat()
                    max_date = valid_dates.max().isoformat()
                    
                    # Query complaints in date range to find duplicate candidates
                    comp_repo = ComplaintRepository(client)
                    res = client.table("complaints") \
                                .select("complaint_text, complaint_date, business_unit_id") \
                                .gte("complaint_date", min_date) \
                                .lte("complaint_date", max_date) \
                                .execute()
                    existing_db_complaints = res.data if res.data else []
        except Exception as e:
            # Log issue but don't fail validation completely (fallback to in-file deduplication only)
            print(f"Non-blocking duplicate candidate check error: {e}")

        # Run validation
        return ValidationService.validate_csv_data(df, business_units, existing_db_complaints)

    @classmethod
    def import_records(cls, client, records):
        """
        Security: Performs complete backend revalidation on the incoming records
        before executing the batch insert into Supabase complaints table.
        """
        if not records:
            return {
                "success": True,
                "imported_count": 0,
                "message": "No records supplied for import."
            }

        # 1. Convert incoming JSON list of dicts to a pandas DataFrame
        df = pd.DataFrame(records)

        # 2. Fetch active business units
        bu_repo = BusinessUnitRepository(client)
        try:
            business_units = bu_repo.get_all()
        except Exception as e:
            return {
                "success": False,
                "error": f"Database Error: Failed to retrieve business units. ({str(e)})"
            }

        # 3. Fetch existing complaints for the date range to revalidate duplicate candidates
        existing_db_complaints = []
        try:
            if "complaint_date" in df.columns and not df.empty:
                dates = pd.to_datetime(df["complaint_date"].dropna(), errors='coerce')
                valid_dates = dates[~dates.isna()]
                if not valid_dates.empty:
                    min_date = valid_dates.min().isoformat()
                    max_date = valid_dates.max().isoformat()
                    
                    res = client.table("complaints") \
                                .select("complaint_text, complaint_date, business_unit_id") \
                                .gte("complaint_date", min_date) \
                                .lte("complaint_date", max_date) \
                                .execute()
                    existing_db_complaints = res.data if res.data else []
        except Exception as e:
            print(f"Non-blocking duplicate revalidation check error: {e}")

        # 4. Revalidate using ValidationService
        # Note: Validated records already have mapped fields, so we map them again
        # We can construct a mock mapping of df columns for the validator
        validation_result = ValidationService.validate_csv_data(df, business_units, existing_db_complaints)

        if not validation_result.get("success"):
            return {
                "success": False,
                "error": f"Import failed during secure revalidation: {validation_result.get('error')}"
            }

        valid_records = validation_result.get("valid_records", [])
        if not valid_records:
            return {
                "success": True,
                "imported_count": 0,
                "message": "No valid records passed secure backend revalidation."
            }

        # 5. Remove temporary business_unit name string before writing to DB
        db_ready_records = []
        for rec in valid_records:
            db_ready = {k: v for k, v in rec.items() if k != "business_unit"}
            db_ready_records.append(db_ready)

        # 6. Insert valid records into Supabase complaints table
        comp_repo = ComplaintRepository(client)
        try:
            inserted = comp_repo.insert_batch(db_ready_records)
            return {
                "success": True,
                "imported_count": len(inserted),
                "message": f"Successfully imported {len(inserted)} records."
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Database Error: Failed to insert records. ({str(e)})"
            }
