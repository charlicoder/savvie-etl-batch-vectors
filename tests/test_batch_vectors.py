import sys
import os
import unittest
import json
import gzip
import tempfile
import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from lib.batch_vectors import BatchVector


# Mock the SentenceTransformer to return a fixed embedding
class MockSentenceTransformer:
    def __init__(self):
        pass

    def encode(self, texts):
        # Return a fixed-size embedding vector (384 dimensions with 0.1 values for the mock)
        return np.array([0.1] * 384)


class TestBatchVectorIntegration(unittest.TestCase):
    def setUp(self):
        # Create a temporary gzip file with sample product data
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".gz")
        sample_data = [
            {
                "surrogateProductId": "1",
                "title": "Product 1",
                "description": "Description 1",
            },
            {
                "surrogateProductId": "2",
                "title": "Product 2",
                "description": "Description 2",
            },
        ]
        with gzip.open(self.temp_file.name, "wt", encoding="utf-8") as f:
            for item in sample_data:
                f.write(json.dumps(item) + "\n")

        self.conf = {}  # Configuration can be mocked or set as needed
        self.model = MockSentenceTransformer()
        self.logger = None  # Logger can be mocked or set as needed

    def tearDown(self):
        os.remove(self.temp_file.name)  # Clean up the temporary file

    def test_process_surrogate_products_vector_file(self):
        # Create an instance of BatchVector with the mocked model
        batch_vector = BatchVector(self.conf, self.model, self.logger)

        # Process the surrogate products vector file
        vectors = batch_vector.process_products_file(self.temp_file.name)

        # Verify the results
        expected_vectors = [
            {"surrogateProductId": "1", "embedding": [0.1] * 384},
            {"surrogateProductId": "2", "embedding": [0.1] * 384},
        ]
        self.assertEqual(len(vectors), len(expected_vectors))
        for vector, expected_vector in zip(vectors, expected_vectors):
            self.assertEqual(
                vector["surrogateProductId"], expected_vector["surrogateProductId"]
            )
            self.assertEqual(vector["embedding"], expected_vector["embedding"])


if __name__ == "__main__":
    unittest.main()
