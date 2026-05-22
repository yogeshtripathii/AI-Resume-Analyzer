from flask import Blueprint, jsonify
from services.db_service import get_all_history, get_latest_analysis, get_top_matches

# Define the blueprint for dashboard routes
dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """
    Returns high-level statistics for the dashboard.
    """
    history = get_all_history()
    latest = get_latest_analysis()
    top_matches = get_top_matches(limit=3)
    
    stats = {
        "total_analyzed": len(history),
        "latest_analysis": latest,
        "top_matches": top_matches,
        "recent_history": history[:5] # Last 5 records
    }
    
    return jsonify(stats)

@dashboard_bp.route('/api/dashboard/history', methods=['GET'])
def get_full_history():
    """
    Returns the complete list of analyzed resumes.
    """
    history = get_all_history()
    return jsonify(history)

@dashboard_bp.route('/api/dashboard/top-scores', methods=['GET'])
def get_top_scores():
    """
    Returns the resumes with the highest match scores.
    """
    top_matches = get_top_matches(limit=10)
    return jsonify(top_matches)
