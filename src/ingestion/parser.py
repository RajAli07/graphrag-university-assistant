import os
import pandas as pd
import json

os.makedirs("data/processed", exist_ok=True)

def parse_raw_data():
    print("🔄 Starting raw data parsing for Galgotias University corpus...")
    
    # 1. Parse Courses CSV
    courses_path = "data/raw/galgotias_university_courses.csv"
    if os.path.exists(courses_path):
        df_courses = pd.read_csv(courses_path)
        df_courses.to_json("data/processed/processed_courses.json", orient="records", indent=4)
        print(f"✅ Parsed {len(df_courses)} courses successfully.")
    
    # 2. Parse Faculty JSON
    faculty_path = "data/raw/galgotias_university_faculty_directory.json"
    if os.path.exists(faculty_path):
        with open(faculty_path, 'r') as f:
            faculty_data = json.load(f)
        print(f"✅ Loaded {len(faculty_data)} faculty records successfully.")
        
    # 3. Parse Ordinances & Circulars Markdown
    ordinance_path = "data/raw/galgotias_academic_ordinances.md"
    if os.path.exists(ordinance_path):
        with open(ordinance_path, 'r') as f:
            ordinance_text = f.read()
        print(f"✅ Loaded Academic Ordinances ({len(ordinance_text)} chars).")

    circulars_path = "data/raw/galgotias_amendment_circulars.md"
    if os.path.exists(circulars_path):
        with open(circulars_path, 'r') as f:
            circulars_text = f.read()
        print(f"✅ Loaded Amendment Circulars ({len(circulars_text)} chars).")

if __name__ == "__main__":
    parse_raw_data()
