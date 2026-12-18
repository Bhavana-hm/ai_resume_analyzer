from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'/'job_roles.csv'
def analyze_skill_gap(candidate_skills,role):
    df=pd.read_csv(DATA); rows=df[df.role==role]
    if rows.empty: raise ValueError(f'Unknown job role: {role}')
    row=rows.iloc[0]; req=[x.strip() for x in row.required_skills.split(';') if x.strip()]; pref=[x.strip() for x in row.preferred_skills.split(';') if x.strip()]
    lookup={s.lower() for s in candidate_skills}; matched=[s for s in req if s.lower() in lookup]
    return {'role':role,'matched':matched,'missing_required':[s for s in req if s.lower() not in lookup],'missing_preferred':[s for s in pref if s.lower() not in lookup],'coverage':round(100*len(matched)/max(len(req),1),1)}
