def score_resume(text,sections,skills):
    checks={'Contact details present':bool(sections.get('contact_information')),'Professional summary present':bool(sections.get('professional_summary')),'Skills section present':bool(sections.get('skills')),'Education section present':bool(sections.get('education')),'Projects section present':bool(sections.get('projects')),'Experience or internship section present':bool(sections.get('experience') or sections.get('internships')),'At least five recognized skills':len(skills)>=5,'Resume has meaningful text':len(text.split())>=80}
    score=round(sum(checks.values())/len(checks)*100)
    feedback=[f'Add or improve: {name.lower()}.' for name,ok in checks.items() if not ok]
    if len(text.split())<80: feedback.append('The extracted resume is very short; check whether all pages were parsed.')
    if not feedback: feedback=['Your resume includes the main sections checked by this basic analyzer. Review clarity, relevance and measurable outcomes manually.']
    return {'score':score,'checks':checks,'feedback':feedback}
