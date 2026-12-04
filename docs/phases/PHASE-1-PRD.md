# Phase 1: Product Requirements Document (PRD)

## GraphRAG-Based University Knowledge Assistant

- **Author:** Raj Ali
- **Project:** Galgotias University CSE(AI) Knowledge Assistant
- **Status:** In Progress / Drafted

## 1. Project Overview & Objective

An enterprise-grade, multi-hop GraphRAG conversational assistant designed to bridge the gap between unstructured university documents (ordinances, circulars) and structured academic data (course catalogs, faculty directories) with zero hallucination and strict citation tracking.

## 2. Target User Personas

- **Students (Primary):** Querying prerequisites, attendance policies, backlog promotion rules, and credit requirements for B.Tech CSE (AI).
- **Faculty / Academic Advisors (Secondary):** Verifying dynamic policy overrides, checking circular conflicts, and mapping course prerequisites.

## 3. Core Functional Requirements

- **Hybrid Retrieval:** Combine Neo4j/NetworkX graph traversal (for multi-hop logical rules) with ChromaDB vector similarity (for semantic text search).
- **Dynamic Policy Conflict Resolution:** Handle amendment circulars that supersede older ordinance clauses (e.g., attendance relaxation for hackathons).
- **Role-Based Access Control (RBAC):** Secure endpoints for Student, Faculty, and Admin roles.
- **Audit Logging:** Full query trace and hallucination score monitoring.

## 4. Success Metrics & Acceptance Criteria

- 100% accurate citation of source document IDs (e.g., ).
- Sub-second retrieval latency on local development environments.
