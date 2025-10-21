import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from lib.config import Config
from lib.eb_service import EBService


class TestEBService(unittest.TestCase):
    def setUp(self):
        conf = Config("../conf_defaults.yaml")
        self.eb = EBService(conf)

    def test_init(self):
        self.assertIsNotNone(self.eb)

    def test_send_event(self):
        print("test_send_event")
        self.eb.send_event()
        # self.assertIsNotNone(self.config.eb_service)


if __name__ == "__main__":
    unittest.main()
