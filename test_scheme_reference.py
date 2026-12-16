import unittest
from gramagyan_app import QueryIn, ask_scheme
class SchemeTests(unittest.TestCase):
    def test_english(self):
        self.assertEqual(ask_scheme(QueryIn(query="farmer"))["citations"],["GG-AGRI-01"])
    def test_hindi(self):
        self.assertTrue(ask_scheme(QueryIn(query="आयुष्मान",language="hi"))["supported"])
    def test_abstain(self):
        self.assertFalse(ask_scheme(QueryIn(query="teleportation"))["supported"])
