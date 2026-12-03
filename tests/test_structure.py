import pathlib
import unittest

class JavaProjectSmokeTest(unittest.TestCase):
    def test_maven_descriptor(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        self.assertTrue((root / "pom.xml").exists(), "pom.xml required")

    def test_java_sources(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        sources = list((root / "src").rglob("*.java"))
        self.assertTrue(sources, "at least one Java source file required")

if __name__ == "__main__":
    unittest.main()
