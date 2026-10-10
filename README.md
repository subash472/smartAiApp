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

1. Push this project to a GitHub repository.
2. Log in to Render and choose **New > Blueprint**.
3. Connect the repository and deploy the `render.yaml` Blueprint.

Render builds the app with `pip install -r requirements.txt` and starts it
bound to Render's public service port. It will provide a public HTTPS URL that
can be opened from any modern browser.

### Important data and privacy limitations

This app currently has no login or access controls. Anyone who can reach its
public URL can use its patient-record features, so use demo data only. The app
stores data in SQLite, and Render's default filesystem is temporary; records
may be lost when the service restarts or is redeployed. Before using real
patient information, add authentication and use secure, persistent storage
appropriate to your privacy and compliance requirements.

## Files included

- `app.py` - Flask application server
- `templates/` - HTML templates
- `static/` - CSS/JS assets
- `requirements.txt` - Python dependencies
- `Procfile` - deployment startup command
- `PROJECT_ABSTRACT_AND_REPORT.md` - project abstract and report content
- `SmartCare_AI_MCA_Presentation.pptx` - project PPT
- `SmartCare_AI_Abstract.pdf` - abstract PDF
