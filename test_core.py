import unittest
from core import generate_release

class TestChangelog(unittest.TestCase):
    def test_minor_and_breaking(self):
        r1 = generate_release("1.2.3", ["feat(cli): add json flag", "fix: typo"])
        self.assertEqual(r1["next_version"], "1.3.0")
        r2 = generate_release("1.2.3", ["feat(core)!: drop v1 schema"])
        self.assertEqual(r2["next_version"], "2.0.0")

if __name__ == "__main__":
    unittest.main()
