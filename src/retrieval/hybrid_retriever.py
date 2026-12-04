import re
from typing import Dict, Any, List
from src.retrieval.vector_store import get_chroma_collection
from src.graph.traversal import UniversityGraphTraverser


class HybridGraphRAGRetriever:
    def __init__(self):
        self.collection = get_chroma_collection()
        self.traverser = UniversityGraphTraverser()

    def extract_course_codes(self, query: str) -> List[str]:
        return list(set(re.findall(r"\b[A-Z]{2,5}\d{3,4}\b", query.upper())))

    def retrieve(self, query: str, top_k: int = 6) -> Dict[str, Any]:
        # 1. Vector Similarity Search
        vec_results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )

        semantic_hits = []
        amended_clauses_detected = set()

        if vec_results and vec_results.get("documents"):
            docs = vec_results["documents"][0]
            metas = vec_results["metadatas"][0]
            dists = vec_results["distances"][0]

            for doc, meta, dist in zip(docs, metas, dists):
                similarity = round(1 - float(dist), 4)
                semantic_hits.append({
                    "content": doc,
                    "metadata": meta,
                    "similarity_score": similarity
                })
                if meta.get("source_type") == "circular" and meta.get("amends"):
                    amended_clauses_detected.add(meta["amends"])

        # 2. Entity Extraction & Multi-Hop Graph Traversal
        course_codes = self.extract_course_codes(query)
        graph_contexts = []
        for code in course_codes:
            details = self.traverser.get_course_details(code)
            if details:
                graph_contexts.append(details)

        # 3. Conflict & Superseding Policy Detection
        conflict_notes = []
        has_ordinance = any(h["metadata"].get("source_type") == "ordinance" for h in semantic_hits)
        has_circular = any(h["metadata"].get("source_type") == "circular" for h in semantic_hits)

        if has_ordinance and has_circular:
            conflict_notes.append(
                "POLICY OVERRIDE DETECTED: Both Base Ordinance (REV-03) and Amendment Circulars were retrieved. "
                "Per Ordinance Clause 7.2, Amendment Circulars prevail over base ordinance rules within their stated scope."
            )

        # 4. Build Structured Grounded Context for LLM / API
        citations = []
        for h in semantic_hits:
            doc_id = h["metadata"].get("doc_id", "Unknown")
            src_type = h["metadata"].get("source_type", "document").upper()
            clause = h["metadata"].get("clause_id", "")
            label = f"[{src_type}] {doc_id}" + (f" (Clause {clause})" if clause else "")
            if label not in citations:
                citations.append(label)

        return {
            "query": query,
            "detected_entities": {
                "course_codes": course_codes
            },
            "graph_traversal_results": graph_contexts,
            "semantic_vector_results": semantic_hits,
            "policy_conflict_resolution": conflict_notes,
            "verified_citations": citations
        }


if __name__ == "__main__":
    retriever = HybridGraphRAGRetriever()
    sample_query = "What are the prerequisites for CSAI501 and does a hackathon give attendance relaxation?"
    result = retriever.retrieve(sample_query)
    print("\n🔍 Query:", result["query"])
    print("📌 Citations:", result["verified_citations"])
    print("⚠️ Conflict Notes:", result["policy_conflict_resolution"])
    print("🕸️ Graph Matches:", len(result["graph_traversal_results"]))
