from pypdf import PdfReader
from docx import Document
MAX_BYTES=5*1024*1024

def validate_upload(uploaded):
    name=getattr(uploaded,'name','').lower()
    if not (name.endswith('.pdf') or name.endswith('.docx')): raise ValueError('Unsupported file. Upload a PDF or DOCX file.')
    if uploaded.size==0: raise ValueError('The uploaded file is empty.')
    if uploaded.size>MAX_BYTES: raise ValueError('File is larger than the 5 MB limit.')

def extract_resume_text(uploaded):
    data=uploaded.getvalue()
    name=uploaded.name.lower()
    try:
        if name.endswith('.pdf'):
            import io
            reader=PdfReader(io.BytesIO(data))
            if reader.is_encrypted:
                try: reader.decrypt('')
                except Exception: raise ValueError('This PDF is password-protected. Upload an unlocked PDF.')
            text='\n'.join((page.extract_text() or '') for page in reader.pages)
            if not text.strip(): raise ValueError('No selectable text was found. This may be a scanned/image-only PDF; run OCR on it and upload the searchable PDF.')
            return text
        import io
        doc=Document(io.BytesIO(data))
        text='\n'.join(p.text for p in doc.paragraphs)
        for table in doc.tables:
            for row in table.rows: text+='\n'+' | '.join(cell.text for cell in row.cells)
        if not text.strip(): raise ValueError('No readable text was found in the DOCX file.')
        return text
    except ValueError: raise
    except Exception as exc: raise ValueError(f'Could not read this resume. Check that the file is valid and not corrupted. Details: {exc}') from exc
