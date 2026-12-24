"""MCP server exposing document QA tools to any MCP client (Claude, Cursor, etc.).
Run:  pip install -r requirements.txt && python server.py
"""
import os
from mcp.server.fastmcp import FastMCP
from core import DocIndex

index = DocIndex(os.path.join(os.path.dirname(__file__), "sample_docs"))
mcp = FastMCP("doc-qa")

@mcp.tool()
def list_documents() -> list:
    """List available documents with their sizes."""
    return index.list_documents()

@mcp.tool()
def search_documents(query: str, top_k: int = 3) -> list:
    """Search documents by keyword relevance (TF-IDF) and return ranked snippets with source names."""
    return index.search(query, top_k)

@mcp.tool()
def get_document(name: str) -> str:
    """Return the full text of one document by name."""
    return index.get_document(name)

if __name__ == "__main__":
    mcp.run()
