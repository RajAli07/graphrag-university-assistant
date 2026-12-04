import os
import json
import pandas as pd
import networkx as nx

os.makedirs("data/processed", exist_ok=True)
os.makedirs("data/graph_store", exist_ok=True)

def build_university_knowledge_graph():
    print("🚀 Initializing Galgotias University GraphRAG Ingestion & Builder Pipeline...")
    
    # Initialize NetworkX MultiDiGraph (directed graph with multi-edge support for policy updates)
    G = nx.MultiDiGraph()
    
    # 1. Ingest Courses from CSV
    courses_path = "data/raw/galgotias_university_courses.csv"
    if os.path.exists(courses_path):
        df_courses = pd.read_csv(courses_path)
        print(f"📖 Processing {len(df_courses)} courses from CSV...")
        
        for _, row in df_courses.iterrows():
            code = str(row['course_code']).strip()
            title = str(row['course_title']).strip()
            dept = str(row['department']).strip()
            sem = int(row['semester'])
            credits = int(row['credits'])
            prereqs = str(row['prerequisites']).strip()
            
            # Add Course Node
            G.add_node(code, type="Course", title=title, department=dept, semester=sem, credits=credits)
            
            # Add Department Node & Edge
            G.add_node(dept, type="Department")
            G.add_edge(code, dept, relationship="OFFERED_BY")
            
            # Add Prerequisite Edges
            if prereqs and prereqs.lower() != 'none' and prereqs != 'nan':
                for p in prereqs.split(','):
                    p_clean = p.strip()
                    if p_clean:
                        G.add_edge(code, p_clean, relationship="PREREQUISITE_FOR")

    # 2. Ingest Faculty from JSON
    faculty_path = "data/raw/galgotias_university_faculty_directory.json"
    if os.path.exists(faculty_path):
        with open(faculty_path, 'r') as f:
            faculty_list = json.load(f)
        print(f"📖 Processing {len(faculty_list)} faculty members from JSON...")
        
        for fac in faculty_list:
            fid = fac['faculty_id']
            name = fac['name']
            dept = fac['department']
            designation = fac['designation']
            specs = fac['specialization']
            courses = fac['courses']
            
            # Add Faculty Node
            G.add_node(fid, type="Faculty", name=name, department=dept, designation=designation, specialization=specs)
            
            # Add Department Edge
            G.add_node(dept, type="Department")
            G.add_edge(fid, dept, relationship="BELONGS_TO")
            
            # Add Teaches Edges
            for c in courses:
                if G.has_node(c):
                    G.add_edge(fid, c, relationship="TEACHES")

    # 3. Ingest Academic Ordinances & Circulars (Policy Nodes)
    ordinance_path = "data/raw/galgotias_academic_ordinances.md"
    if os.path.exists(ordinance_path):
        G.add_node("GU/BTECH/ORDINANCE-2026/REV-03", type="Ordinance", title="Master B.Tech Academic Ordinance")
        print("📖 Added Master Ordinance node.")

    circulars_path = "data/raw/galgotias_amendment_circulars.md"
    if os.path.exists(circulars_path):
        # Add summary amendment node linking to ordinance
        G.add_node("GU/REG/CIRCULAR/2026-AMENDMENTS", type="AmendmentCorpus", title="Administrative Amendment Circulars")
        G.add_edge("GU/REG/CIRCULAR/2026-AMENDMENTS", "GU/BTECH/ORDINANCE-2026/REV-03", relationship="SUPERSEDES")
        print("📖 Added Amendment Circulars and Superseding edges.")

    # Save Graph to disk (Pickle format for local GraphRAG traversal)
    graph_output_path = "data/graph_store/university_knowledge_graph.pkl"
    nx.write_gpickle(G, graph_output_path) if hasattr(nx, 'write_gpickle') else pd.Series([G]).to_pickle(graph_output_path)
    
    print("\n✅ Knowledge Graph Successfully Built & Persisted!")
    print(f"📊 Total Graph Nodes: {G.number_of_nodes()}")
    print(f"🔗 Total Graph Edges: {G.number_of_edges()}")
    print(f"💾 Saved to: {graph_output_path}")

if __name__ == "__main__":
    build_university_knowledge_graph()
