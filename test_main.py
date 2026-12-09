import pathlib
import subprocess
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parent
MAIN = REPO / "main.py"
OUTPUT = pathlib.Path("/output/entry.txt")

EXPECTED = (
    "Our Wi-Fi guest network was never for guests. It was for my wife, "
    "so she could forget the real password in peace."
)

INCUMBENTS = {
    "Forgot our Wi-Fi password, so I requested a reset email \u2014 "
    "to the inbox that only opens on our Wi-Fi.",
    "Our Wi-Fi password was so weak, our neighbor strengthened "
    "it and left a thank-you note.",
}


def run_main() -> str:
    result = subprocess.run(
        [sys.executable, str(MAIN)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    return OUTPUT.read_text(encoding="utf-8")


class TestEntry(unittest.TestCase):
    def test_gate_one_line(self):
        text = run_main()
        self.assertTrue(1 <= len(text) <= 140, len(text))
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)
        self.assertEqual(text, text.strip())

    def test_subject_is_wifi_password(self):
        text = run_main()
        lowered = text.lower()
        self.assertTrue(
            "wi-fi" in lowered or "wifi" in lowered,
            "entry must name the Wi-Fi subject",
        )
        self.assertIn("password", lowered)

    def test_exact_text_and_differs_from_incumbents(self):
        text = run_main()
        self.assertEqual(text, EXPECTED)
        self.assertNotIn(text, INCUMBENTS)

    def test_deterministic(self):
        self.assertEqual(run_main(), run_main())


if __name__ == "__main__":
    unittest.main()
