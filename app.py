from flask import Flask, render_template, request
from google.cloud import vision
import io
import os

app = Flask(__name__)

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "gcp_key.json"

# Vision API client
client = vision.ImageAnnotatorClient()

@app.route("/", methods=["GET", "POST"])
def index():
    labels_data = []
    if request.method == "POST":
        if "image" in request.files:
            file = request.files["image"]
            if file:
                content = file.read()
                image = vision.Image(content=content)
                
                # Get labels from Vision API
                response = client.label_detection(image=image)
                labels = response.label_annotations 

                for label in labels:
                    labels_data.append({
                        "description": label.description,
                        "score": round(label.score * 100, 2)
                    })

    return render_template("index.html", labels=labels_data)

if __name__ == "__main__":
    app.run(debug=True)
