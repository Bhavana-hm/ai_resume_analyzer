import re
HEADERS={
 'professional_summary':['summary','professional summary','profile','objective','career objective'],
 'skills':['skills','technical skills','core competencies','technical expertise'],
 'education':['education','academic background','qualification'],
 'experience':['experience','work experience','employment history','professional experience'],
 'internships':['internship','internships','training'],
 'projects':['projects','academic projects','personal projects'],
 'certifications':['certifications','certificates','licenses'],
 'achievements':['achievements','awards','accomplishments']}

def extract_sections(text):
    lines=[x.strip() for x in text.splitlines() if x.strip()]
    sections={'contact_information':'\n'.join(x for x in lines[:8] if re.search(r'@|\+?\d[\d ()-]{7,}',x))}
    current=None; buffers={k:[] for k in HEADERS}
    for line in lines:
        norm=re.sub(r'[^a-z ]','',line.lower()).strip()
        found=None
        for key,aliases in HEADERS.items():
            if norm in aliases: found=key; break
        if found: current=found; continue
        if current: buffers[current].append(line)
    sections.update({k:'\n'.join(v).strip() for k,v in buffers.items()})
    return sections
