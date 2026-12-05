from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional

from src.retrieval.hybrid_retriever import HybridGraphRAGRetriever
from src.graph.traversal import UniversityGraphTraverser

app = FastAPI(
    title="Galgotias University GraphRAG Knowledge Assistant",
    description="Institutional Academic Intelligence Portal for Ordinances, Courses, and Faculty.",
    version="1.0.0"
)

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

app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

retriever = HybridGraphRAGRetriever()
traverser = UniversityGraphTraverser()


class QueryRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5


# --- Institutional Web UI Routes ---
@app.get("/", include_in_schema=False)
def serve_home():
    return FileResponse("frontend/templates/index.html")


@app.get("/assistant", include_in_schema=False)
def serve_assistant():
    return FileResponse("frontend/templates/assistant.html")


@app.get("/explorer", include_in_schema=False)
def serve_explorer():
    return FileResponse("frontend/templates/explorer.html")


@app.get("/faculty", include_in_schema=False)
def serve_faculty():
    return FileResponse("frontend/templates/faculty.html")


# --- REST API Endpoints ---
@app.get("/api/v1/health")
def health_check():
    return {
        "status": "online",
        "system": "Galgotias University GraphRAG Assistant",
        "author": "Raj Ali"
    }


@app.post("/api/v1/query")
def execute_hybrid_query(req: QueryRequest):
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Query string cannot be empty.")
    try:
        return retriever.retrieve(req.query, top_k=req.top_k)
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
