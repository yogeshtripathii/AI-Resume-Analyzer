import unittest
import os
import json
from services.pdf_service import extract_text_from_pdf, clean_text
from services.db_service import save_analysis, get_all_history

class TestServices(unittest.TestCase):
    
    def test_text_cleaning(self):
        """Test the text cleaning utility."""
        raw_text = "Hello   World\n\nNew  Line"
        cleaned = clean_text(raw_text)
        self.assertEqual(cleaned, "Hello World\nNew Line")

    def test_json_storage(self):
        """Test saving and retrieving from JSON storage."""
        filename = "test_resume.pdf"
        jd = "Test Job Description"
        result = {"match_score": 80, "summary": "Good"}
        
        path = save_analysis(filename, jd, result)
        self.assertTrue(os.path.exists(path))
        
        history = get_all_history()
        self.assertGreater(len(history), 0)
        self.assertEqual(history[0]['filename'], filename)
        
        # Cleanup
        if os.path.exists(path):
            os.remove(path)

if __name__ == '__main__':
    unittest.main()
