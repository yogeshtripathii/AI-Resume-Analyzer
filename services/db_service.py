import json
import os
from datetime import datetime

# Paths
RESULTS_DIR = 'results'

def ensure_results_dir():
    """Ensures the results directory exists."""
    try:
        if not os.path.exists(RESULTS_DIR):
            os.makedirs(RESULTS_DIR)
    except Exception as e:
        print(f"Directory creation error: {e}")

def save_analysis(filename, job_description, analysis_result):
    """Saves analysis with error handling."""
    ensure_results_dir()
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    record_id = f"analysis_{timestamp}"
    
    record = {
        "id": record_id,
        "filename": filename,
        "job_description": job_description,
        "analysis_result": analysis_result,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    file_path = os.path.join(RESULTS_DIR, f"{record_id}.json")
    
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(record, f, indent=4)
        return file_path
    except (IOError, OSError) as e:
        print(f"File writing error: {e}")
        return None

def get_all_history():
    """Reads history with corrupted file detection."""
    ensure_results_dir()
    history = []
    
    if not os.path.exists(RESULTS_DIR):
        return []

    try:
        for file_name in os.listdir(RESULTS_DIR):
            if file_name.endswith('.json'):
                file_path = os.path.join(RESULTS_DIR, file_name)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        record = json.load(f)
                        history.append(record)
                except (json.JSONDecodeError, IOError) as e:
                    print(f"Skipping corrupted file {file_name}: {e}")
                    continue
        
        history.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
        return history
    except Exception as e:
        print(f"Error fetching history: {e}")
        return []

def get_latest_analysis():
    history = get_all_history()
    return history[0] if history else None

def get_top_matches(limit=5):
    history = get_all_history()
    sorted_history = sorted(
        history, 
        key=lambda x: x.get('analysis_result', {}).get('match_score', 0), 
        reverse=True
    )
    return sorted_history[:limit]
