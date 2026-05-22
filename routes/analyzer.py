import os
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from services.pdf_service import extract_text_from_pdf
from services.orchestrator import perform_full_analysis
from services.db_service import save_analysis

# Define the blueprint for analyzer routes
analyzer_bp = Blueprint('analyzer', __name__)

UPLOAD_FOLDER = 'uploads'

@analyzer_bp.route('/api/upload', methods=['POST'])
def upload_resume():
    """API to upload and parse a resume."""
    if 'resume' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['resume']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file and file.filename.lower().endswith('.pdf'):
        try:
            filename = secure_filename(file.filename)
            file_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(file_path)
            
            # Parse PDF
            text = extract_text_from_pdf(file_path)
            if text:
                return jsonify({
                    "message": "Resume uploaded and parsed successfully",
                    "filename": filename,
                    "extracted_text": text
                })
            return jsonify({"error": "Failed to parse resume"}), 500
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    
    return jsonify({"error": "Invalid file type. Only PDFs are allowed"}), 400

@analyzer_bp.route('/api/analyze', methods=['POST'])
def analyze():
    """API to run the full analysis pipeline."""
    data = request.json
    if not data:
        return jsonify({"error": "Missing request data"}), 400
        
    resume_text = data.get('resume_text')
    job_description = data.get('job_description')
    filename = data.get('filename', 'uploaded_resume.pdf')

    if not resume_text or not job_description:
        return jsonify({"error": "Missing resume text or job description"}), 400

    # Execute Full Orchestration
    result = perform_full_analysis(resume_text, job_description)
    
    if "error" in result:
        return jsonify(result), 500

    # Save the full report to JSON history
    save_analysis(filename, job_description, result)
    
    return jsonify(result)
