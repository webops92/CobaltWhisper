# test_cobaltwhisper.py
"""
Tests for CobaltWhisper module.
"""

import unittest
from cobaltwhisper import CobaltWhisper

class TestCobaltWhisper(unittest.TestCase):
    """Test cases for CobaltWhisper class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CobaltWhisper()
        self.assertIsInstance(instance, CobaltWhisper)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CobaltWhisper()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
