import os
import pandas as pd
import networkx as nx
from typing import Dict, List, Any

GRAPH_PATH = "data/graph_store/university_knowledge_graph.pkl"


class UniversityGraphTraverser:
    def __init__(self, graph_path: str = GRAPH_PATH):
        if not os.path.exists(graph_path):
            raise FileNotFoundError(f"Graph store not found at {graph_path}. Run builder.py first.")
        loaded = pd.read_pickle(graph_path)
        self.G: nx.MultiDiGraph = loaded.iloc[0] if isinstance(loaded, pd.Series) else loaded

    def get_course_details(self, course_code: str) -> Dict[str, Any]:
        code = course_code.upper().strip()
        if not self.G.has_node(code):
            return {}
        node_data = dict(self.G.nodes[code])
        node_data["course_code"] = code

        # Direct prerequisites (outgoing PREREQUISITE_FOR edges in builder)
        direct_prereqs = [
            target for _, target, data in self.G.out_edges(code, data=True)
            if data.get("relationship") == "PREREQUISITE_FOR"
        ]

        # Recursive multi-hop prerequisite chain
        all_prereqs = []
        visited = set()

        def dfs_prereq(curr: str, depth: int = 1):
            for _, nxt, edata in self.G.out_edges(curr, data=True):
                if edata.get("relationship") == "PREREQUISITE_FOR" and nxt not in visited:
                    visited.add(nxt)
                    nxt_title = self.G.nodes[nxt].get("title", "Foundational Course") if self.G.has_node(nxt) else "External/Foundation"
                    all_prereqs.append({
                        "hop": depth,
                        "from_course": curr,
                        "prerequisite_code": nxt,
                        "prerequisite_title": nxt_title
                    })
                    dfs_prereq(nxt, depth + 1)

        dfs_prereq(code)

        # Faculty teaching this course (incoming TEACHES edges)
        instructors = []
        for src, _, data in self.G.in_edges(code, data=True):
            if data.get("relationship") == "TEACHES" and self.G.has_node(src):
                fac = self.G.nodes[src]
                instructors.append({
                    "faculty_id": src,
                    "name": fac.get("name"),
                    "designation": fac.get("designation"),
                    "specialization": fac.get("specialization")
                })

        # Courses unlocked by completing this course
        unlocked_courses = [
            src for src, _, data in self.G.in_edges(code, data=True)
            if data.get("relationship") == "PREREQUISITE_FOR"
        ]

        return {
            "course": node_data,
            "direct_prerequisites": direct_prereqs,
            "multi_hop_prerequisite_chain": all_prereqs,
            "instructors": instructors,
            "unlocks_advanced_courses": unlocked_courses
        }

    def get_faculty_by_topic_or_name(self, keyword: str) -> List[Dict[str, Any]]:
        kw = keyword.lower().strip()
        matches = []
        for node_id, data in self.G.nodes(data=True):
            if data.get("type") == "Faculty":
                name = str(data.get("name", "")).lower()
                spec = str(data.get("specialization", "")).lower()
                dept = str(data.get("department", "")).lower()
                if kw in name or kw in spec or kw in dept:
                    taught = [
                        target for _, target, edata in self.G.out_edges(node_id, data=True)
                        if edata.get("relationship") == "TEACHES"
                    ]
                    matches.append({
                        "faculty_id": node_id,
                        "name": data.get("name"),
                        "department": data.get("department"),
                        "designation": data.get("designation"),
                        "specialization": data.get("specialization"),
                        "teaches_courses": taught
                    })
        return matches

    def get_policy_hierarchy(self) -> List[Dict[str, str]]:
        relations = []
        for u, v, data in self.G.edges(data=True):
            if data.get("relationship") == "SUPERSEDES":
                relations.append({
                    "amendment_node": u,
                    "relationship": "SUPERSEDES",
                    "base_ordinance": v
                })
        return relations
