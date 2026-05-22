# Deployment Guide - AI Resume Analyzer

This guide outlines the steps to deploy the AI Resume Analyzer to production environments.

## Prerequisites
1.  **GitHub Repository**: Push your code to a GitHub/GitLab repository.
2.  **Gemini API Key**: Obtain your key from the [Google AI Studio](https://aistudio.google.com/).
3.  **Production WSGI Server**: Use `gunicorn` for production.

Update `requirements.txt`:
```text
gunicorn
flask
pdfplumber
google-generativeai
python-dotenv
flask-sqlalchemy
flask-cors
```

---

## Option 1: Render (Easiest)
Render is great for Flask apps. Note that the free tier has "ephemeral storage," meaning files in `uploads/` and `results/` will be deleted when the app restarts.

1.  **Create Web Service**: Connect your GitHub repo.
2.  **Environment**: Select `Python`.
3.  **Build Command**: `pip install -r requirements.txt`
4.  **Start Command**: `gunicorn app:app`
5.  **Environment Variables**:
    - `GEMINI_API_KEY`: `your_actual_key`
    - `SECRET_KEY`: `your_random_secret`
    - `PYTHON_VERSION`: `3.9.0` (or higher)

---

## Option 2: Railway (Best for Persistence)
Railway allows you to mount a "Volume" so your JSON results are never lost.

1.  **New Project**: Deploy from GitHub repo.
2.  **Variables**: Add `GEMINI_API_KEY` and `SECRET_KEY`.
3.  **Volume (Crucial)**:
    - Go to **Settings** -> **Volumes**.
    - Create a Volume and mount it to `/app/results` and another to `/app/uploads`.
    - This ensures your JSON analysis files stay permanent.

---

## Option 3: VPS (DigitalOcean / AWS / Linode)
For full control using Ubuntu.

1.  **Setup Server**:
    ```bash
    sudo apt update
    sudo apt install python3-pip python3-venv nginx
    ```
2.  **Clone & Setup**:
    ```bash
    git clone your-repo-url
    cd ai-resume-analyzer
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3.  **Environment Variables**:
    Create a `.env` file in the root folder.
4.  **Process Management**:
    Use `systemd` to keep the app running:
    ```ini
    # /etc/systemd/system/resume_ai.service
    [Service]
    ExecStart=/path/to/venv/bin/gunicorn --bind 0.0.0.0:5000 app:app
    Restart=always
    ```
5.  **Reverse Proxy**:
    Configure Nginx to point to `localhost:5000`.

---

## Critical Note on JSON Storage
Since this project uses **file handling** instead of a database:
- **Render/Heroku**: Files are temporary. Use a Volume or a cloud storage service (like AWS S3) if you need permanent history.
- **Railway/VPS**: Files are permanent as long as you use Volumes or don't delete the folders.

## Security Checklist
- [ ] Set `debug=False` in `app.py`.
- [ ] Change `SECRET_KEY` to a long, complex string.
- [ ] Never commit your `.env` file to GitHub.
- [ ] Use HTTPS (SSL) for all deployments.
