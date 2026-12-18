from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf_report(a):
    buf=BytesIO(); doc=SimpleDocTemplate(buf,pagesize=A4,rightMargin=40,leftMargin=40,topMargin=40,bottomMargin=40); styles=getSampleStyleSheet(); story=[]
    story += [Paragraph('AI Resume Analysis Report',styles['Title']),Paragraph(f"Resume: {a.get('filename','Uploaded resume')}",styles['Normal']),Spacer(1,12)]
    story += [Paragraph(f"Resume quality estimate: {a['quality']['score']}/100",styles['Heading2']),Paragraph('This is an educational estimate, not a hiring decision.',styles['Normal']),Spacer(1,10)]
    story += [Paragraph('Detected skills',styles['Heading2']),Paragraph(', '.join(a['skills']) if a['skills'] else 'No recognized skills detected.',styles['BodyText']),Spacer(1,10)]
    story += [Paragraph('Top job recommendations',styles['Heading2'])]
    data=[['Job role','Match score','Matched skills']]+[[r['role'],str(r['match_score'])+'%',r['matched_skills']] for r in a['roles'][:10]]
    table=Table(data,colWidths=[130,75,300]); table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#173B68')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),8)])); story += [table,Spacer(1,12)]
    story += [Paragraph('Resume improvement suggestions',styles['Heading2'])]
    for x in a['quality']['feedback']: story.append(Paragraph('• '+x,styles['BodyText']))
    story += [Spacer(1,10),Paragraph('Responsible use',styles['Heading2']),Paragraph('This tool provides career guidance only. Scores are approximate and must not be used for automatic hiring or rejection. Missing keywords do not prove missing abilities.',styles['BodyText'])]
    doc.build(story); return buf.getvalue()
