$ProjectPath = "C:\Users\BHAVANA H M\Downloads\ai_resume_analyzer_complete\ai_resume_analyzer"

Set-Location $ProjectPath

if (Test-Path ".\.venv\Scripts\Activate.ps1") {
    .\.venv\Scripts\Activate.ps1
}
else {
    Write-Host "Virtual environment not found. Please check the .venv folder."
    exit
}

Write-Host "Starting AI Resume Analyzer..."
python -m streamlit run app.py
