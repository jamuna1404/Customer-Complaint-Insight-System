from collections import defaultdict

class ComplaintRepository:
    def __init__(self, client):
        """
        Initializes the repository with a configured Supabase client.
        """
        self.client = client

    def insert_batch(self, complaints_data):
        """
        Inserts a list of formatted complaint dictionaries into the complaints table.
        """
        if not complaints_data:
            return []
        response = self.client.table("complaints").insert(complaints_data).execute()
        return response.data

    def get_statistics(self):
        """
        Retrieves database-level metrics: total complaints, latest update date,
        active data source count, and pipeline status.
        """
        # Fetch total complaints count
        total_res = self.client.table("complaints").select("complaint_id", count="exact").limit(0).execute()
        total_count = total_res.count if total_res.count is not None else 0

        # Fetch latest updated record
        latest_res = self.client.table("complaints").select("created_at").order("created_at", descending=True).limit(1).execute()
        latest_update = latest_res.data[0]["created_at"] if latest_res.data else None

        # Fetch distinct sources
        sources_res = self.client.table("complaints").select("complaint_source").execute()
        sources = set(row["complaint_source"] for row in sources_res.data) if sources_res.data else set()
        sources_count = len(sources)

        return {
            "total_complaints": total_count,
            "latest_update": latest_update,
            "sources_count": sources_count,
            "processing_status": "Idle"
        }

    def get_recent_activity(self):
        """
        Reconstructs recent batch upload activity by grouping complaints by complaint_source
        and created_at timestamp (truncated to the minute).
        This is a temporary derived ingestion-history mechanism since the database schema lacks
        a dedicated imports logging table.
        """
        res = self.client.table("complaints").select("complaint_source, created_at").order("created_at", descending=True).limit(200).execute()
        if not res.data:
            return []
        
        # Group in-memory by source and minute-level timestamp
        batches = defaultdict(int)
        source_map = {}
        for row in res.data:
            created_at = row["created_at"]
            if not created_at:
                continue
            # Extract up to minute precision: "YYYY-MM-DDTHH:MM"
            minute_key = created_at[:16].replace("T", " ")
            batches[minute_key] += 1
            source_map[minute_key] = row["complaint_source"]
            
        activity = []
        for idx, (minute, count) in enumerate(sorted(batches.items(), reverse=True)):
            activity.append({
                "id": idx + 1,
                "name": f"CSV Import Batch",
                "source": source_map[minute],
                "records": count,
                "date": minute,
                "status": "Completed"
            })
        return activity[:10]
