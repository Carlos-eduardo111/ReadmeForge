import unittest

from readmeforge.generator import generate_readme


class GenerateReadmeTests(unittest.TestCase):
    def test_english_readme_contains_project_details(self):
        result = generate_readme("TinyTool", "A useful little tool.")
        self.assertIn("# TinyTool", result)
        self.assertIn("A useful little tool.", result)
        self.assertIn("## Installation", result)

    def test_portuguese_labels(self):
        result = generate_readme("MinhaFerramenta", "Uma ferramenta simples.", "pt")
        self.assertIn("## Instalação", result)
        self.assertIn("## Recursos", result)

    def test_empty_name_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_readme("", "A description")

    def test_invalid_language_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_readme("Tool", "A description", "fr")


if __name__ == "__main__":
    unittest.main()
