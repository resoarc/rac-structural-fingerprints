import ast
import unittest
from rac_similarity import fingerprint, similarity

def fp(source):
    return fingerprint(ast.parse(source).body[0])

class FingerprintTests(unittest.TestCase):
    def test_alpha_rename(self):
        self.assertEqual(fp("def f(x): return x+1")["alpha_sha256"], fp("def g(y): return y+1")["alpha_sha256"])
    def test_literal_difference(self):
        self.assertNotEqual(fp("def f(): return 1")["alpha_sha256"], fp("def g(): return 2")["alpha_sha256"])
    def test_operator_difference(self):
        self.assertNotEqual(fp("def f(x): return x+1")["alpha_sha256"], fp("def f(x): return x-1")["alpha_sha256"])
    def test_candidate_not_equivalence(self):
        def model(name, source):
            return {"project":name,"files":[{"path":"sample.py","features":{"symbols":[{"name":"f","start":1,"sha256":name,"fingerprint":fp(source)}]}}]}
        result=similarity([model("a","def f(x): return x+1"),model("b","def g(y): return y+1")],min_nodes=1)
        self.assertEqual(result["matches"][0]["kind"],"normalized_structure")
        self.assertEqual(result["matches"][0]["semantic_equivalence"],"unverified")
