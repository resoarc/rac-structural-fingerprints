# RAC structural fingerprints

Existing standalone Python module from ResoArc Analysis Core. It generates structural fingerprints for Python AST nodes and compares candidates using normalized identifiers and multiset Jaccard similarity of node-type trigrams. It preserves literal differences in the normalized hash.

```python
import ast
from rac_similarity import fingerprint
a = fingerprint(ast.parse("def f(x): return x + 1").body[0])
b = fingerprint(ast.parse("def g(y): return y + 1").body[0])
assert a["alpha_sha256"] == b["alpha_sha256"]
```

Run the synthetic tests using Python 3.10+: `python -m unittest -v`.

Structural similarity is a review hint, not semantic equivalence, ownership or permission to reuse. Normalization is not scope-aware. Hashes are not anonymization; do not publish fingerprints of confidential source. Pair limits do not eliminate worst-case resource risks. The full Analysis Core, models and private datasets are excluded. AI-assisted development. No open-source license is assigned to this preview yet.

https://resoarc.com/
