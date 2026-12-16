import unittest
from app import retrieve
class RetrievalTests(unittest.TestCase):
    def test_languages(self):
        for query in ["scholarship","छात्रवृत्ति","వ్యవసాయం","kisan"]:
            with self.subTest(query=query): self.assertTrue(retrieve(query)["supported"])
    def test_abstain(self):
        self.assertFalse(retrieve("quantum teleportation")["supported"])
        self.assertEqual(retrieve(" ")["sources"],[])
    def test_source_label(self):
        self.assertEqual(retrieve("healthcare")["sources"][0]["id"],"healthcare")
if __name__ == "__main__": unittest.main()
