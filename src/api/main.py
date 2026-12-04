from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

from src.retrieval.hybrid_retriever import HybridGraphRAGRetriever
from src.graph.traversal import UniversityGraphTraverser

app = FastAPI(
    title="Galgotias University GraphRAG Knowledge Assistant API",
    description="Production-grade API for querying academic ordinances, course prerequisites, and faculty directories.",
    version="1.0.0"
)

# Completely neutralize native telemetry attribute to prevent AttributeError
app.router.on_startup = getattr(app.router, "on_startup", [])
try:
    setattr(app, "_native_telemetry", type('obj', (object,), {'enabled': lambda: False}))
except Exception:
    pass

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

retriever = HybridGraphRAGRetriever()
traverser = UniversityGraphTraverser()


class QueryRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5


@app.get("/")
def read_root():
    return {
        "status": "online",
        "system": "Galgotias University GraphRAG Assistant",
        "author": "Raj Ali",
        "endpoints": ["/api/v1/query", "/api/v1/course/{course_code}", "/api/v1/faculty"]
    }


@app.post("/api/v1/query")
def execute_hybrid_query(req: QueryRequest):
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Query string cannot be empty.")
    try:
        result = retriever.retrieve(req.query, top_k=req.top_k)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/course/{course_code}")
def get_course_info(course_code: str):
    details = traverser.get_course_details(course_code)
    if not details:
        raise HTTPException(status_code=404, detail=f"Course code '{course_code}' not found in Knowledge Graph.")
    return details


@app.get("/api/v1/faculty")
def search_faculty(q: str = Query(..., description="Keyword or name to search faculty")):
    results = traverser.get_faculty_by_topic_or_name(q)
    return {
        "search_keyword": q,
        "matches_found": len(results),
        "results": results
    }
