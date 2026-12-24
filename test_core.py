import os, unittest
from core import DocIndex
class TestDocIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.idx = DocIndex(os.path.join(os.path.dirname(__file__), "sample_docs"))
    def test_list(self): self.assertGreaterEqual(len(self.idx.list_documents()), 2)
    def test_search_ranks_relevant_first(self):
        r = self.idx.search("retrieval augmented generation embeddings")
        self.assertTrue(r); self.assertEqual(r[0]["name"], "rag_overview.txt")
    def test_get_missing(self): self.assertIn("not found", self.idx.get_document("nope.txt"))
if __name__ == "__main__": unittest.main()
