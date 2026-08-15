class BusinessUnitRepository:
    def __init__(self, client):
        """
        Initializes the repository with a configured Supabase client.
        """
        self.client = client

    def get_all(self):
        """
        Retrieves all business units from the database.
        """
        response = self.client.table("business_units").select("*").execute()
        return response.data

    def get_by_name(self, name):
        """
        Retrieves a business unit matching the specified name (case-insensitive search).
        """
        response = self.client.table("business_units").select("*").ilike("name", name.strip()).execute()
        return response.data[0] if response.data else None
