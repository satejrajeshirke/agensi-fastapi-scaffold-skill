import unittest
from scripts.scaffold import generate_router


class TestFastAPIScaffoldSkill(unittest.TestCase):
    def test_generate_router(self):
        code = generate_router("item")
        self.assertIn("prefix='/items'", code)
        self.assertIn("def list_items():", code)


if __name__ == "__main__":
    unittest.main()
