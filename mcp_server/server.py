import os
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import requests

load_dotenv()

NOTION_API_KEY=os.getenv("NOTION_API_KEY")
if NOTION_API_KEY is None:
    raise ValueError("NOTION_API_KEY is not set")
  
app=FastAPI(title="MCP Server")

NOTION_BASE_URL="https://api.notion.com/v1"
NOTION_PARENT_PAGE=os.getenv("NOTION_PARENT_PAGE")
if not NOTION_PARENT_PAGE:
    raise ValueError("NOTION_PARENT_PAGE must be set in .env")
### Models
# class CreatePageRequest(BaseModel):
#     title: str
#     children: list | None = None

class AppendBlockRequest(BaseModel):
    page_id: str
    text: str
    
def notion_headers():
  return {
    "Authorization":f"Bearer {NOTION_API_KEY}",
    "Notion-Version":"2022-06-28",
    "Content-Type":"application/json"
  }
  
# @app.post("/create_page")
# def create_page(req:CreatePageRequest):
#   url=f"{NOTION_BASE_URL}/pages"
#   payload = {
#         "parent": {"type": "page_id", "page_id": os.getenv("NOTION_PARENT_PAGE")},
#         "properties": {
#             "title": {
#                 "title": [{"text": {"content": req.title}}]
#             }
#         },
#     }
  
#   if req.children:
#     payload["children"]=[
#       {
#         "object":"block",
#         "type":"paragraph",
#         "paragraph":{"rich_text":[{"text":{"content":c}}]}
#       } for c in req.children
#     ]
    
#   res=requests.post(url,headers=notion_headers(),json=payload)
  
#   if res.status_code >= 400:
#         raise HTTPException(status_code=res.status_code, detail=res.text)

#   return {"status": "page_created", "response": res.json()}


@app.post("/append_block")
def append_block(req:AppendBlockRequest):
  url=f"{NOTION_BASE_URL}/blocks/{req.page_id}/children"
  
  payload={
    "children":[{
      "object":"block",
      "type":"paragraph",
      "paragraph":{"rich_text":[{"text":{"content":req.text}}]}
    }]
  }
  
  res=requests.patch(url,headers=notion_headers(),json=payload)
  
  if res.status_code>=400:
    raise HTTPException(status_code=res.status_code,detail=res.text)
  
  return {"status":"ok"}

def start():
  port=int(os.getenv("NOTION_MCP_PORT", 8004))
  uvicorn.run("server:app",host="0.0.0.0",port=port,reload=False)
  
if __name__=="__main__":
  start()