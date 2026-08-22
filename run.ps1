if (-not (Test-Path ".venv")) {
    Write-Host "Create the virtual environment first:"
    Write-Host "python -m venv .venv"
    exit 1
}

& ".\.venv\Scripts\Activate.ps1"
streamlit run app.py
