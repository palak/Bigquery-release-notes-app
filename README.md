# BigQuery Release Notes Flask App

## Overview
This is a simple Flask web application that fetches the BigQuery release notes RSS feed
(`https://docs.cloud.google.com/feeds/bigquery-release-notes.xml`) and displays them
with a modern, premium UI.

## Project Structure (as created in the artifact directory)
```
app.py                     # Flask entry point
requirements.txt           # Python dependencies
templates/
    index.html             # Jinja2 template
static/
    css/
        style.css          # Premium CSS styling
```

## Setup
1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the development server**
   ```bash
   python app.py
   ```
   The app will be available at `http://127.0.0.1:5000/`.

## Deploy (optional)
For production you can use a WSGI server such as **gunicorn**:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

Feel free to copy the files from the artifact directory to your own project folder
(`D:/webbieninjas/PROJECTS/agy-cli-projects/bq-releases-notes`) and run the steps above.
