# MCP Document QA Server

A small [Model Context Protocol](https://modelcontextprotocol.io) server that exposes
document search as tools any MCP client (Claude Desktop, Cursor, etc.) can call.
Built as proof-of-work for AI automation / agent roles: MCP tools + retrieval.

## Tools
- `list_documents()` — list indexed documents
- `search_documents(query, top_k=3)` — TF-IDF ranked search with snippets + source names
- `get_document(name)` — full text of one document

## Run
```bash
pip install -r requirements.txt
python server.py
```

## Test (no dependencies)
```bash
python -m unittest test_core -v
```

## Design notes
- `core.py` is pure Python (TF-IDF over local .txt/.md files) so the retrieval logic
  is unit-testable without the MCP SDK; swap in FAISS/embeddings for semantic search.
- `server.py` is a thin FastMCP wrapper exposing the core as MCP tools.
- Drop your own files into `sample_docs/` to index them.

## Author
Ehtisham Elahi — final-year BSCS, AI/ML & RAG. github.com/ehti-shigri
