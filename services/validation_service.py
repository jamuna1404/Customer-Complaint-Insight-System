import pandas as pd
import numpy as np
from datetime import datetime

class ValidationService:
    # Synonym mappings for CSV headers (lowercased)
    COLUMN_SYNONYMS = {
        "complaint_text": ["complaint_text", "complaint", "text", "description", "complaint text", "details", "body"],
        "business_unit": ["business_unit", "business_unit_name", "business unit", "unit", "department", "division"],
        "complaint_date": ["complaint_date", "complaint date", "date", "timestamp", "created_date", "occurred_at"],
        "complaint_channel": ["complaint_channel", "complaint channel", "channel", "medium", "source_channel"],
        "city": ["city", "customer_city", "customer city", "town"],
        "state": ["state", "customer_state", "customer state", "region"],
        "title": ["title", "subject", "headline", "topic"]
    }

    ALLOWED_CHANNELS = {"App", "Web", "Email", "Call"}

    @classmethod
    def map_headers(cls, csv_headers):
        """
        Maps CSV headers to recognized internal columns.
        Returns a dictionary mapping internal keys to their corresponding CSV header names.
        """
        mapping = {}
        detected = []
        
        for internal_col, synonyms in cls.COLUMN_SYNONYMS.items():
            for header in csv_headers:
                normalized_header = str(header).strip().lower().replace("_", " ").replace("-", " ")
                # Also check exact matches or matches against synonyms
                if header in synonyms or normalized_header in [s.replace("_", " ") for s in synonyms]:
                    mapping[internal_col] = header
                    detected.append(header)
                    break
        return mapping, detected

    @classmethod
    def parse_date(cls, date_val):
        """
        Parses a date string, explicitly supporting:
        - DD-MM-YYYY (or DD/MM/YYYY)
        - YYYY-MM-DD (or YYYY/MM/DD)
        Returns a datetime object or raises ValueError.
        Does not silently reinterpret ambiguous dates incorrectly.
        """
        if pd.isna(date_val) or not str(date_val).strip():
            raise ValueError("Empty date value")
        
        date_str = str(date_val).strip().replace("T", " ")
        
        # Split date and optional time parts
        parts = date_str.split()
        date_part = parts[0].replace("/", "-")
        time_part = parts[1] if len(parts) > 1 else "00:00:00"
        
        # Parse time components (HH:MM:SS or HH:MM or HH)
        time_components = time_part.split(":")
        hour = int(time_components[0])
        minute = int(time_components[1]) if len(time_components) > 1 else 0
        second = int(time_components[2]) if len(time_components) > 2 else 0
        
        # Parse date components
        date_components = date_part.split("-")
        if len(date_components) != 3:
            raise ValueError(f"Invalid date format: {date_str}")
            
        # Check if first component is Year (4 digits)
        if len(date_components[0]) == 4:
            year = int(date_components[0])
            month = int(date_components[1])
            day = int(date_components[2])
        # Check if last component is Year (4 digits)
        elif len(date_components[2]) == 4:
            day = int(date_components[0])
            month = int(date_components[1])
            year = int(date_components[2])
        else:
            raise ValueError(f"Ambiguous or unsupported date format: {date_str}")
            
        # Validate date components (e.g. invalid month/day values will raise ValueError)
        return datetime(year, month, day, hour, minute, second)

    @classmethod
    def validate_csv_data(cls, df, business_units, existing_db_complaints=None):
        """
        Validates the Pandas DataFrame of raw complaints against business and schema rules.
        - df: The raw Pandas DataFrame
        - business_units: List of business unit dicts from DB
        - existing_db_complaints: List of dicts with existing DB complaints for deduplication
        
        Returns:
            dict containing counts, mapping details, sample errors, warnings, and valid parsed records.
        """
        # Map headers
        mapping, detected_cols = cls.map_headers(df.columns)
        
        # Check required columns
        required_keys = ["complaint_text", "business_unit", "complaint_date"]
        missing_required = [req for req in required_keys if req not in mapping]
        
        if missing_required:
            return {
                "success": False,
                "error": f"Missing required column(s) after mapping: {', '.join(missing_required)}",
                "missing_required": missing_required,
                "detected_columns": list(df.columns)
            }
            
        # Cache of business units: lowercase name -> ID
        bu_cache = {bu["name"].strip().lower(): bu["business_unit_id"] for bu in business_units}
        
        # Build existing complaints cache for DB-level duplicate candidate checking
        db_duplicates = set()
        if existing_db_complaints:
            for c in existing_db_complaints:
                txt = c.get("complaint_text", "").strip().lower()
                bu_id = c.get("business_unit_id")
                # Parse date to compare
                date_str = c.get("complaint_date")
                if date_str:
                    try:
                        # Convert ISO format to standardized format or compare string prefix
                        # postgrest returns dates like 2026-08-14T21:40:50+00:00 or 2026-08-14 21:40:50
                        dt = pd.to_datetime(date_str)
                        date_key = dt.strftime("%Y-%m-%d %H:%M")
                        db_duplicates.add((txt, date_key, bu_id))
                    except Exception:
                        pass

        # Track results
        valid_records = []
        validation_errors = []
        warnings = []
        
        # Track in-file duplicates using: (text, formatted_date_key, business_unit_id)
        seen_in_file = set()
        
        # Read column headers mapped
        csv_text_col = mapping["complaint_text"]
        csv_bu_col = mapping["business_unit"]
        csv_date_col = mapping["complaint_date"]
        
        csv_channel_col = mapping.get("complaint_channel")
        csv_city_col = mapping.get("city")
        csv_state_col = mapping.get("state")
        csv_title_col = mapping.get("title")

        # Process each row
        for idx, row in df.iterrows():
            row_num = idx + 1 # 1-based index for user display
            
            # Check for completely empty row
            if row.isnull().all():
                continue
                
            # 1. Text Check
            text_val = row.get(csv_text_col)
            if pd.isna(text_val) or str(text_val).strip() == "":
                validation_errors.append({
                    "row": row_num,
                    "column": csv_text_col,
                    "error": "Missing complaint description / text"
                })
                continue
            text_str = str(text_val).strip()
            
            # 2. Date Check
            date_val = row.get(csv_date_col)
            if pd.isna(date_val) or str(date_val).strip() == "":
                validation_errors.append({
                    "row": row_num,
                    "column": csv_date_col,
                    "error": "Missing complaint date"
                })
                continue
            
            try:
                # Standardize date format using the custom parser
                complaint_date = cls.parse_date(date_val)
            except Exception as e:
                validation_errors.append({
                    "row": row_num,
                    "column": csv_date_col,
                    "error": f"Invalid date format or value: '{date_val}' (Error: {str(e)})"
                })
                continue
            
            # 3. Business Unit Check
            bu_val = row.get(csv_bu_col)
            if pd.isna(bu_val) or str(bu_val).strip() == "":
                validation_errors.append({
                    "row": row_num,
                    "column": csv_bu_col,
                    "error": "Missing business unit"
                })
                continue
            
            bu_str = str(bu_val).strip()
            bu_id = bu_cache.get(bu_str.lower())
            if not bu_id:
                validation_errors.append({
                    "row": row_num,
                    "column": csv_bu_col,
                    "error": f"Unknown business unit: '{bu_str}'"
                })
                continue

            # 4. In-File Duplicate Candidate Check
            # Use lowercased text and minute-level precision date for duplicate detection
            date_key = complaint_date.strftime("%Y-%m-%d %H:%M")
            row_key = (text_str.lower(), date_key, bu_id)
            
            if row_key in seen_in_file:
                warnings.append({
                    "row": row_num,
                    "type": "Duplicate Candidate (In-File)",
                    "message": f"Row {row_num} is a duplicate candidate of a previous row in this file and was skipped."
                })
                continue
            seen_in_file.add(row_key)

            # 5. Database Duplicate Candidate Check
            if row_key in db_duplicates:
                warnings.append({
                    "row": row_num,
                    "type": "Duplicate Candidate (Database)",
                    "message": f"Row {row_num} matches an existing database record (duplicate candidate) and was skipped."
                })
                continue

            # 6. Parse optional fields
            # Channel
            channel_val = "Web"
            if csv_channel_col:
                raw_channel = str(row.get(csv_channel_col, "Web")).strip()
                # Coerce case-insensitive matching
                matched_channel = next((c for c in cls.ALLOWED_CHANNELS if c.lower() == raw_channel.lower()), None)
                if matched_channel:
                    channel_val = matched_channel
                elif raw_channel and not pd.isna(row.get(csv_channel_col)):
                    # Log mapping warning, default to Web
                    warnings.append({
                        "row": row_num,
                        "type": "Invalid Channel Value",
                        "message": f"Invalid channel '{raw_channel}' coerced to 'Web'."
                    })
            
            # City / State
            city_val = str(row.get(csv_city_col)).strip() if csv_city_col and not pd.isna(row.get(csv_city_col)) else None
            state_val = str(row.get(csv_state_col)).strip() if csv_state_col and not pd.isna(row.get(csv_state_col)) else None
            
            # Title
            title_val = None
            if csv_title_col and not pd.isna(row.get(csv_title_col)):
                title_val = str(row.get(csv_title_col)).strip()
            
            if not title_val:
                # Derive title from text
                title_val = text_str[:30] + "..." if len(text_str) > 30 else text_str

            # Construct normalized, validated dict
            valid_records.append({
                "business_unit": bu_str,
                "business_unit_id": bu_id,
                "complaint_source": "CSV",
                "title": title_val,
                "complaint_text": text_str,
                "complaint_date": complaint_date.isoformat(),
                "complaint_channel": channel_val,
                "city": city_val,
                "state": state_val,
                "status": "Open",
                # AI columns remain explicitly NULL as they are enriched in future stages
                "sentiment": None,
                "category": None,
                "priority": None,
                "keywords": None,
                "language": None
            })

        return {
            "success": True,
            "total_rows": len(df),
            "valid_count": len(valid_records),
            "invalid_count": len(validation_errors),
            "detected_columns": detected_cols,
            "validation_errors": validation_errors,
            "warnings": warnings,
            "valid_records": valid_records
        }
