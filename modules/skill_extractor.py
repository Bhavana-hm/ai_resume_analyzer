from pathlib import Path
import pandas as pd, re
DATA=Path(__file__).resolve().parents[1]/'data'/'skill_dictionary.csv'

def _pattern(skill):
    escaped=re.escape(skill.strip())
    # Boundary-aware matching handles C++, C#, .NET, Node.js and similar names.
    return re.compile(r'(?<![a-z0-9])'+escaped+r'(?![a-z0-9])',re.I)

def extract_skills(text):
    df=pd.read_csv(DATA); found=[]
    for skill in df['skill'].dropna().astype(str):
        if _pattern(skill).search(text): found.append(skill)
    return sorted(set(found),key=str.lower)
