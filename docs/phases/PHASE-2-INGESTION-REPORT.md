# Phase 2 Completion Report: Data Ingestion & Knowledge Graph Construction
## GraphRAG-Based University Knowledge Assistant

- **Author:** Raj Ali
- **Project:** Galgotias University CSE(AI) Knowledge Assistant
- **Branch:** `phase-2-ingestion-graph`
- **Date:** December 5, 2026
- **Status:** Completed Successfully

## 1. Overview of Work Completed
In this phase, we implemented the foundational data ingestion pipeline and built a persistent Knowledge Graph using Python and NetworkX, mapping the complete Galgotias University B.Tech CSE (AI) academic ecosystem.

## 2. Ingestion Parser Metrics (`src/ingestion/parser.py`)
- **Course Catalog Ingestion:** Successfully parsed `galgotias_university_courses.csv`, extracting **287 detailed engineering courses** spanning semesters 3 through 8 with prerequisite dependencies.
- **Faculty Directory Ingestion:** Processed `galgotias_university_faculty_directory.json`, mapping **55 faculty records** across departments, designations, specializations, and assigned courses.
- **Academic Ordinances & Circulars:** Loaded Master Ordinance REV-03 (`galgotias_academic_ordinances.md`) and 20 chronological amendment circulars (`galgotias_amendment_circulars.md`) for dynamic policy conflict resolution testing.

## 3. Knowledge Graph Construction & Persistence (`src/graph/builder.py`)
- **Graph Engine:** Utilized NetworkX `MultiDiGraph` to support multi-edge policy updates and directional prerequisite chains.
- **Nodes Created:** 
  - Course Nodes (with semester, department, credits, and titles)
  - Faculty Nodes (with IDs, designations, and specializations)
  - Department Nodes
  - Ordinance and Amendment Policy Nodes
- **Edges Established:**
  - `PREREQUISITE_FOR` (Course-to-Course dependencies)
  - `OFFERED_BY` / `BELONGS_TO` (Entity-to-Department mapping)
  - `TEACHES` (Faculty-to-Course assignment)
  - `SUPERSEDES` (Amendment-to-Ordinance rule updates)
- **Final Graph Statistics:**
  - **Total Graph Nodes:** 397
  - **Total Graph Edges:** 766
  - **Persistence Store:** Serialized and saved to `data/graph_store/university_knowledge_graph.pkl`

## 4. Next Phase Objectives
- **Phase 3:** Hybrid Retrieval Engine (Combining NetworkX graph traversal with ChromaDB vector similarity search).
