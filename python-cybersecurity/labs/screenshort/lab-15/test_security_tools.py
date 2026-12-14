import unittest
from security_tools import is_valid_port, is_suspicious_login


class TestSecurityTools(unittest.TestCase):

    def test_valid_port(self):
        self.assertTrue(is_valid_port(443))

    def test_port_zero_invalid(self):
        self.assertFalse(is_valid_port(0))

    def test_port_too_high_invalid(self):
        self.assertFalse(is_valid_port(65536))

    def test_suspicious_login_threshold_reached(self):
        self.assertTrue(is_suspicious_login(5))

    def test_suspicious_login_below_threshold(self):
        self.assertFalse(is_suspicious_login(3))


if __name__ == "__main__":
    unittest.main()