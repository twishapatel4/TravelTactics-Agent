import os
import requests
from dotenv import load_dotenv

load_dotenv()

NOTION_SERVER_URL = os.getenv("MCP_NOTION_URL", "http://localhost:8004")
NOTION_PARENT_PAGE = os.getenv("NOTION_PARENT_PAGE")  # Existing page UUID

def append_to_page(text: str):
    url = f"{NOTION_SERVER_URL}/append_block"
    payload = {
        "page_id": NOTION_PARENT_PAGE,
        "text": text
    }
    response = requests.post(url, json=payload)
    if response.status_code >= 400:
        raise Exception(f"Failed to append to Notion page: {response.text}")
    return response.json()
