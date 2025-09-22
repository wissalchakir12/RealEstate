from pyairtable import Api
from agno.tools import tool
import os

AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")
AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")
AIRTABLE_TABLE_ID = os.getenv("AIRTABLE_TABLE_ID")
CHANGES_TABLE_ID = "tblutcXWf4e7m87qp"

@tool(name="get_all_records", description="Get all records from the table")
def get_all_records():
    api = Api(AIRTABLE_API_KEY)
    table = api.table(AIRTABLE_BASE_ID, AIRTABLE_TABLE_ID)
    return table.all()

@tool(name="add_record", description="Add a record to the table")
def add_record(data: dict):
    api = Api(AIRTABLE_API_KEY)
    table = api.table(AIRTABLE_BASE_ID, AIRTABLE_TABLE_ID)
    return table.create(data)

@tool(name="update_record", description="Update a record in the table")
def update_record(record_id: str, data: dict):
    api = Api(AIRTABLE_API_KEY)
    table = api.table(AIRTABLE_BASE_ID, AIRTABLE_TABLE_ID)
    return table.update(record_id, data)

@tool(name="add_changes", description="Add a record to the changes table")
def add_changes(data: dict):
    api = Api(AIRTABLE_API_KEY)
    table = api.table(AIRTABLE_BASE_ID, CHANGES_TABLE_ID)
    return table.create(data)
