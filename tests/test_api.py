import unittest
import json
from app import create_app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_index_route(self):
        """Test the home page loads."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_history_api(self):
        """Test the dashboard history API."""
        response = self.client.get('/api/dashboard/history')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)

    def test_invalid_upload(self):
        """Test upload with no file."""
        response = self.client.post('/api/upload', content_type='multipart/form-data')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
