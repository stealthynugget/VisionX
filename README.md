# Image Classification Web App using Google Cloud Vision API

## Overview
A Python Flask application that uses Google Cloud Vision API to detect labels in uploaded images.

## Setup Instructions
1. Enable **Google Cloud Vision API** in your GCP console.
2. Create a service account and download the JSON key file. Save it as `gcp_key.json` in the project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open your browser at `http://127.0.0.1:5000`.

## Deployment to Google Cloud Run
1. Install Google Cloud SDK and authenticate:
   ```bash
   gcloud auth login
   ```
2. Build and deploy:
   ```bash
   gcloud run deploy gcp-vision-app --source . --platform managed
   ```
3. Access the public URL provided by Cloud Run.
