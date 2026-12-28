# test_aicodementorlab.py
"""
Tests for AICodeMentorLab module.
"""

import unittest
from aicodementorlab import AICodeMentorLab

class TestAICodeMentorLab(unittest.TestCase):
    """Test cases for AICodeMentorLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AICodeMentorLab()
        self.assertIsInstance(instance, AICodeMentorLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AICodeMentorLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
