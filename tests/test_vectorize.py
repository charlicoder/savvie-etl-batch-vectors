import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from lib.vectorize import VectorEmbedding  # Replace with the correct import for your module

import unittest
from unittest.mock import patch
import numpy as np


class MockSentenceTransformer:
    def __init__(self):
        pass
    
    @staticmethod
    def encode(texts):
        # Return a fixed-size embedding vector (384 dimensions with 0.1 values for the mock)
        return np.array([0.1] * 384)


class TestVectorEmbeddingIntegration(unittest.TestCase):
    
    def test_generate_embeddings(self):
        # Create an instance of VectorEmbedding
        model = MockSentenceTransformer()
        vector_embedding = VectorEmbedding(model)
        
        # Sample input text
        sample_text = "Hello, World! This is a test."
        
        # Expected preprocessed text
        expected_preprocessed_text = "hello world this is a test"
        
        # Expected embedding (mocked to return [0.1] * 384)
        expected_embedding = np.array([0.1] * 384)
        
        # Test the preprocess_text method
        preprocessed_text = vector_embedding.preprocess_text(sample_text)
        self.assertEqual(preprocessed_text, expected_preprocessed_text)
        
        # Test the generate_embeddings method
        embedding = vector_embedding.generate_embeddings(sample_text)
        np.testing.assert_array_equal(embedding, expected_embedding)

if __name__ == '__main__':
    unittest.main()
