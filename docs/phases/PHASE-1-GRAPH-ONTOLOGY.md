# Phase 1: Knowledge Graph Ontology Specification
## GraphRAG University Knowledge Assistant

- **Author:** Raj Ali
- **Status:** Locked

## 1. Entity Nodes
1. **Course** (, , , , )
   - *Source:* `galgotias_university_courses.csv`
2. **Faculty** (, , , , )
   - *Source:* `galgotias_university_faculty_directory.json`
3. **OrdinancePolicy** (, , )
   - *Source:* `galgotias_academic_ordinances.md`
4. **AmendmentCircular** (, Sat Dec  5 01:52:34 IST 2026, , )
   - *Source:* `galgotias_amendment_circulars.md`

## 2. Relationship Edges
- `(Course)-[:PREREQUISITE_FOR]->(Course)`
- `(Course)-[:OFFERED_IN]->(Semester)`
- `(Faculty)-[:TEACHES]->(Course)`
- `(Faculty)-[:BELONGS_TO]->(Department)`
- `(Student)-[:GOVERNED_BY]->(OrdinancePolicy)`
- `(AmendmentCircular)-[:SUPERSEDES]->(OrdinancePolicy)`
