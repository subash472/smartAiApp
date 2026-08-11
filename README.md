# SmartCare AI - MCA Project

## Overview

SmartCare AI is a Flask-based healthcare risk prediction application that evaluates patient vitals and clinical parameters to classify disease risk levels and provide recommendation guidance.

## Local setup

```powershell
cd C:\Users\suba\mca_smartcare_project
python -m pip install -r requirements.txt
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Git initialization and push

If Git is installed and available, run:

```powershell
git init
git branch -M main
git add .
git commit -m "Initial commit: SmartCare AI MCA project"
```

Create a remote repository on GitHub named `smartcare-ai-mca` and then:

```powershell
git remote add origin https://github.com/<your-username>/smartcare-ai-mca.git
git push -u origin main
```

## Render deployment

1. Log in to Render and create a new Web Service.
2. Connect your GitHub repository.
3. Set branch to `main`.
4. Set build command:

```text
pip install -r requirements.txt
```

5. Set start command:

```text
gunicorn app:app
```

Render will assign a public URL such as:

```text
https://<your-app-name>.onrender.com
```

## Files included

- `app.py` - Flask application server
- `templates/` - HTML templates
- `static/` - CSS/JS assets
- `requirements.txt` - Python dependencies
- `Procfile` - deployment startup command
- `PROJECT_ABSTRACT_AND_REPORT.md` - project abstract and report content
- `SmartCare_AI_MCA_Presentation.pptx` - project PPT
- `SmartCare_AI_Abstract.pdf` - abstract PDF
