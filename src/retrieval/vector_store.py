import os
import re
import json
import pandas as pd
import chromadb
from chromadb.utils import embedding_functions

CHROMA_PATH = "data/embeddings"
COLLECTION_NAME = "galgotias_university_kb"


def get_chroma_collection():
    os.makedirs(CHROMA_PATH, exist_ok=True)
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    ef = embedding_functions.DefaultEmbeddingFunction()
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"}
    )
    return collection


def chunk_ordinances(filepath: str):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = []
    current_section = "General"
    lines = text.splitlines()
    buffer = []

    for line in lines:
        if line.startswith("## "):
            if buffer:
                chunks.append((current_section, "\n".join(buffer).strip()))
                buffer = []
            current_section = line.replace("## ", "").strip()
        elif re.match(r"^\d+\.\d+\s+", line.strip()):
            if buffer:
                chunks.append((current_section, "\n".join(buffer).strip()))
                buffer = []
            buffer.append(line.strip())
        else:
            if line.strip():
                buffer.append(line.strip())

    if buffer:
        chunks.append((current_section, "\n".join(buffer).strip()))

    docs = []
    for idx, (sec, content) in enumerate(chunks):
        if len(content) < 20:
            continue
        clause_match = re.match(r"^(\d+\.\d+)", content)
        clause_id = clause_match.group(1) if clause_match else f"SEC-{idx}"
        docs.append({
            "id": f"ORD_{clause_id}_{idx}",
            "text": f"[Ordinance GU/UNIV/ORDINANCE-2026/REV-03 | Section: {sec}] {content}",
            "metadata": {
                "source_type": "ordinance",
                "doc_id": "GU/UNIV/ORDINANCE-2026/REV-03",
                "section": sec,
                "clause_id": clause_id
            }
        })
    return docs


def chunk_circulars(filepath: str):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    sections = re.split(r"(?=^## Circular )", text, flags=re.MULTILINE)
    docs = []
    for idx, sec in enumerate(sections):
        sec = sec.strip()
        if not sec.startswith("## Circular "):
            continue
        header_line = sec.splitlines()[0].replace("## ", "").strip()
        amends_match = re.search(r"\*\*Amends:\*\*\s*(.+)", sec)
        amends_target = amends_match.group(1).strip() if amends_match else "General"
        docs.append({
            "id": f"CIRC_{idx}_{header_line.split()[-1]}",
            "text": sec,
            "metadata": {
                "source_type": "circular",
                "doc_id": header_line,
                "amends": amends_target,
                "priority": "override"
            }
        })
    return docs


def chunk_courses(filepath: str):
    df = pd.read_csv(filepath)
    docs = []
    for _, row in df.iterrows():
        code = str(row["course_code"]).strip()
        title = str(row["course_title"]).strip()
        dept = str(row["department"]).strip()
        sem = str(row["semester"]).strip()
        credits = str(row["credits"]).strip()
        prereq = str(row["prerequisites"]).strip()
        desc = str(row["description"]).strip()

        text = (
            f"Course {code}: {title} | Department: {dept} | Semester: {sem} | "
            f"Credits: {credits} | Prerequisites: {prereq} | Description: {desc}"
        )
        docs.append({
            "id": f"COURSE_{code}",
            "text": text,
            "metadata": {
                "source_type": "course",
                "doc_id": code,
                "department": dept,
                "semester": sem
            }
        })
    return docs


def build_vector_index():
    print("🔄 Building ChromaDB Vector Index for Galgotias University KB...")
    collection = get_chroma_collection()

    all_docs = []
    all_docs.extend(chunk_ordinances("data/raw/galgotias_academic_ordinances.md"))
    all_docs.extend(chunk_circulars("data/raw/galgotias_amendment_circulars.md"))
    all_docs.extend(chunk_courses("data/raw/galgotias_university_courses.csv"))

    ids = [d["id"] for d in all_docs]
    documents = [d["text"] for d in all_docs]
    metadatas = [d["metadata"] for d in all_docs]

    # Upsert in batches of 100
    batch_size = 100
    for i in range(0, len(ids), batch_size):
        collection.upsert(
            ids=ids[i:i + batch_size],
            documents=documents[i:i + batch_size],
            metadatas=metadatas[i:i + batch_size]
        )

    print(f"✅ Vector Index Ready! Total Indexed Chunks: {collection.count()}")


if __name__ == "__main__":
    build_vector_index()
