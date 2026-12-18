import re

def clean_text(text):
    text=text.replace('\u2019',"'").replace('\u2013','-').replace('\u2014','-')
    text=re.sub(r'[^\w\s+#./@-]',' ',text,flags=re.UNICODE)
    text=re.sub(r'\s+',' ',text).strip().lower()
    return text
