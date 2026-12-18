import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from modules.text_cleaner import clean_text
from modules.skill_extractor import extract_skills
from modules.job_matcher import recommend_roles
from modules.skill_gap_analyzer import analyze_skill_gap
from modules.roadmap_generator import generate_roadmap

def test_clean_text_preserves_technical_tokens():
    result=clean_text('C++  C#   .NET Node.js')
    assert 'c++' in result and 'c#' in result and '.net' in result and 'node.js' in result

def test_skill_extraction():
    skills=extract_skills('Built a Python project using Pandas, SQL and scikit-learn.')
    assert {'Python','Pandas','SQL','Scikit-learn'}.issubset(set(skills))

def test_recommendations_are_ranked():
    roles=recommend_roles('Python SQL Excel Pandas Power BI data visualization')
    assert len(roles)>=5
    assert roles[0]['match_score']>=roles[-1]['match_score']

def test_gap_and_roadmap():
    gap=analyze_skill_gap(['Python','Pandas'],'Data Analyst')
    assert 'SQL' in gap['missing_required']
    assert generate_roadmap(gap['missing_required'])
