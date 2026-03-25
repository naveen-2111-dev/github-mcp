from fastapi import APIRouter
from Mcp.inbound_mcp import mcp_handler

router = APIRouter()

@router.get("/in_mcp")
def inbound_mcp_handler(query: str):
    return mcp_handler(query)