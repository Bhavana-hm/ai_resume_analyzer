import os

def generate_feedback(resume_text,top_roles):
    key=os.getenv('GEMINI_API_KEY','').strip()
    if not key:
        roles=', '.join(x['role'] for x in top_roles) or 'no role recommendations yet'
        return ('Gemini is not configured, so here is rule-based feedback. '
                f'Your current top role matches are: {roles}. '
                'Use concise action verbs, quantify project outcomes where truthful, '
                'place the most relevant skills near the top, and tailor project bullets to the target role. '
                'Never add skills or achievements you cannot support.')
    try:
        from google import genai
        client=genai.Client(api_key=key)
        prompt=('Review this resume for educational improvement. Give concise, evidence-based suggestions. '
                'Do not invent facts, skills or achievements. Do not evaluate protected traits. Resume:\n'+resume_text[:12000])
        response=client.models.generate_content(model='gemini-3.5-flash-lite',contents=prompt)
        return response.text or 'The AI service returned no text. Try again later.'
    except Exception as exc:
        return f'Gemini feedback is currently unavailable ({exc}). Use the rule-based feedback shown in the analysis.'

