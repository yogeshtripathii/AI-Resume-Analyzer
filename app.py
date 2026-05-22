import os

from flask import Flask
from flask import request
from flask import jsonify
from flask import render_template

from werkzeug.utils import secure_filename

from services.pdf_service import extract_text_from_pdf
from services.orchestrator import perform_full_analysis

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze_resume():

    try:

        if "resume" not in request.files:

            return jsonify({
                "error": "Resume file missing"
            }), 400

        file = request.files["resume"]

        job_description = request.form.get("job_description")

        if not job_description:

            return jsonify({
                "error": "Job description missing"
            }), 400

        filename = secure_filename(file.filename)

        file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        file.save(file_path)

        resume_text = extract_text_from_pdf(file_path)

        result = perform_full_analysis(
            resume_text,
            job_description
        )

        return jsonify(result)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    #app.run(debug=True)
    app.run(host="0.0.0.0", port=5000)