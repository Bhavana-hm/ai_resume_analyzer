from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from modules.skill_extractor import extract_skills
DATA=Path(__file__).resolve().parents[1]/'data'/'job_roles.csv'

def _roles(): return pd.read_csv(DATA).fillna('')
def recommend_roles(resume_text,skills=None):
    df=_roles(); skills=skills or extract_skills(resume_text); results=[]
    docs=[resume_text]+[(str(r.description)+' '+str(r.required_skills)+' '+str(r.preferred_skills)).replace(';',' ') for r in df.itertuples()]
    try:
        matrix=TfidfVectorizer(ngram_range=(1,2),stop_words='english').fit_transform(docs)
        sims=cosine_similarity(matrix[0:1],matrix[1:]).flatten()
    except ValueError: sims=[0.0]*len(df)
    skillset={s.lower() for s in skills}
    for idx,row in df.iterrows():
        req=[x.strip() for x in row.required_skills.split(';') if x.strip()]
        pref=[x.strip() for x in row.preferred_skills.split(';') if x.strip()]
        matched=[s for s in req if s.lower() in skillset]
        # Hybrid score: role-text similarity plus explicit required-skill coverage.
        coverage=len(matched)/max(len(req),1)
        score=round(min(100, max(0, 100*(0.55*float(sims[idx])+0.45*coverage))),1)
        results.append({'role':row.role,'match_score':score,'matched_skills':', '.join(matched) or 'None detected','missing_required':', '.join([s for s in req if s.lower() not in skillset]) or 'None detected','description':row.description})
    return sorted(results,key=lambda x:x['match_score'],reverse=True)

def match_custom_description(resume_text,job_description):
    vec=TfidfVectorizer(stop_words='english'); mat=vec.fit_transform([resume_text,job_description]); return round(float(cosine_similarity(mat[0:1],mat[1:])[0][0])*100,1)


def recommend_roles_semantic(resume_text,skills=None):
    """Optional embedding-based ranking. Install sentence-transformers separately to use it."""
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise RuntimeError('Semantic matching needs the optional package. Run: pip install sentence-transformers') from exc
    from sklearn.metrics.pairwise import cosine_similarity
    df=_roles(); skills=skills or extract_skills(resume_text); model=SentenceTransformer('all-MiniLM-L6-v2')
    docs=[resume_text]+[(str(r.description)+' '+str(r.required_skills)+' '+str(r.preferred_skills)).replace(';',' ') for r in df.itertuples()]
    vectors=model.encode(docs,normalize_embeddings=True); sims=cosine_similarity([vectors[0]],vectors[1:]).flatten(); lookup={x.lower() for x in skills}; results=[]
    for i,row in df.iterrows():
        req=[x.strip() for x in row.required_skills.split(';') if x.strip()]; matched=[x for x in req if x.lower() in lookup]
        coverage=len(matched)/max(len(req),1); score=round(100*(0.55*float(sims[i])+0.45*coverage),1)
        results.append({'role':row.role,'match_score':score,'matched_skills':', '.join(matched) or 'None detected','missing_required':', '.join([x for x in req if x.lower() not in lookup]) or 'None detected','description':row.description})
    return sorted(results,key=lambda x:x['match_score'],reverse=True)
