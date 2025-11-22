# Setup
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Run the app
uvicorn main:api --port 9999

# Automatic API Documentation
http://127.0.0.1:9999/docs