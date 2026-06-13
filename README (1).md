# Flask CI/CD Project

A simple Flask web app with a full CI/CD pipeline using Jenkins on AWS.

## Project Structure
- `app.py` — Flask web application
- `test_app.py` — Automated tests
- `requirements.txt` — Python dependencies
- `Jenkinsfile` — CI/CD pipeline instructions for Jenkins

## Pipeline Stages
1. Checkout Code — Jenkins pulls code from GitHub
2. Install Dependencies — installs Python packages
3. Run Tests — runs all pytest tests
4. Deploy to App Server — deploys to AWS EC2 via SSH

## How to Run Locally
```bash
python3 -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
pip install -r requirements.txt
python app.py
```
Visit: http://localhost:5000
