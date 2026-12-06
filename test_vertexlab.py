# test_vertexlab.py
"""
Tests for VertexLab module.
"""

import unittest
from vertexlab import VertexLab

class TestVertexLab(unittest.TestCase):
    """Test cases for VertexLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = VertexLab()
        self.assertIsInstance(instance, VertexLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = VertexLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
