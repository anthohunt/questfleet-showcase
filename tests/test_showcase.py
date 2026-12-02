"""Checks that keep the showcase consistent: both READMEs, their images and no private data."""

import hashlib
import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "fr": ROOT / "README.fr.md"}
MAX_FILE_BYTES = 3_000_000

# SHA-256 of lowercase words or word pairs that must never appear in the public
# text (organisation and client names). Stored hashed so the names are not
# published by the test itself.
FORBIDDEN_TERM_HASHES = {
    "f1111223887f55cae7fad3a05608d8662d4523b3320c62b0ced89dcafd414e4f",
    "d0e2ece166bdef23adedfaa3f1c47c9f969270f0fc519185514d58b4c7f6d199",
    "913f75e4c851554a6dec097e9eb2fef5d86c4bc49c6d968753092f063aa3f342",
    "a0d6ba60601339cced8d5164d90ac6fccd008207bf7eda2e28cacce0f25e4c96",
}


def tracked_files():
    out = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout
    return [ROOT / line for line in out.splitlines() if line]


def text_files():
    return [p for p in tracked_files() if p.suffix in {".md", ".svg", ".yml", ".py", ""}]


def headings(path):
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("#")]


def local_targets(path):
    text = path.read_text(encoding="utf-8")
    targets = re.findall(r"\]\(([^)\s]+)\)", text)
    return [t for t in targets if not re.match(r"[a-z]+:", t) and not t.startswith("#")]


class ReadmeTests(unittest.TestCase):
    def test_both_versions_have_the_same_structure(self):
        en, fr = (headings(READMES[k]) for k in ("en", "fr"))
        self.assertEqual(len(en), len(fr), f"EN headings {en} vs FR headings {fr}")
        self.assertEqual(
            [h.split()[0] for h in en], [h.split()[0] for h in fr], "heading levels differ"
        )

    def test_each_version_links_to_the_other(self):
        self.assertIn("(README.fr.md)", READMES["en"].read_text(encoding="utf-8"))
        self.assertIn("(README.md)", READMES["fr"].read_text(encoding="utf-8"))

    def test_local_links_and_images_exist(self):
        for path in READMES.values():
            for target in local_targets(path):
                with self.subTest(readme=path.name, target=target):
                    self.assertTrue((ROOT / target).is_file(), f"missing {target}")

    def test_images_have_alt_text(self):
        for path in READMES.values():
            for alt in re.findall(r"!\[([^\]]*)\]\(", path.read_text(encoding="utf-8")):
                self.assertGreater(len(alt), 20, f"{path.name}: image without useful alt text")

    def test_readme_opens_with_title_and_summary(self):
        for path in READMES.values():
            lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
            self.assertEqual(lines[0], "# QuestFleet", path.name)
            self.assertTrue(lines[1].startswith("**"), f"{path.name}: summary must follow the title")

    def test_french_version_has_accents(self):
        text = READMES["fr"].read_text(encoding="utf-8")
        for word in ("problème", "État", "réservés", "écran"):
            self.assertIn(word, text)


class AssetTests(unittest.TestCase):
    def test_svg_files_are_well_formed(self):
        for path in (ROOT / "docs").glob("*.svg"):
            with self.subTest(svg=path.name):
                root = ET.parse(path).getroot()
                self.assertTrue(root.tag.endswith("svg"))
                self.assertIsNotNone(root.find("{http://www.w3.org/2000/svg}title"))

    def test_gifs_are_valid_and_light_enough(self):
        for path in (ROOT / "docs").glob("*.gif"):
            with self.subTest(gif=path.name):
                data = path.read_bytes()
                self.assertIn(data[:6], (b"GIF87a", b"GIF89a"))
                self.assertLess(len(data), MAX_FILE_BYTES)

    def test_no_tracked_file_is_too_large(self):
        for path in tracked_files():
            self.assertLess(path.stat().st_size, MAX_FILE_BYTES, path.name)


class PrivacyTests(unittest.TestCase):
    PATTERNS = {
        "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
        "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "local path": re.compile(r"(?:/home/|/Users/|[A-Z]:\\\\)"),
        "secret": re.compile(r"(?i)(?:api[_-]?key|secret|password|token)\s*[:=]\s*\S{8,}"),
        "Google Drive link": re.compile(r"drive\.google\.com/(?:file/d|open\?id)/?[\w-]{10,}"),
    }

    def test_no_private_data_in_tracked_text(self):
        for path in text_files():
            if path.name == "test_showcase.py":
                continue
            text = path.read_text(encoding="utf-8")
            for label, pattern in self.PATTERNS.items():
                with self.subTest(file=path.name, check=label):
                    self.assertIsNone(pattern.search(text), f"{label} in {path.name}")

    def test_no_forbidden_names(self):
        for path in text_files():
            words = re.findall(r"[a-zà-ÿ]+", path.read_text(encoding="utf-8").lower())
            terms = set(words) | {f"{a} {b}" for a, b in zip(words, words[1:])}
            hits = {t for t in terms if hashlib.sha256(t.encode()).hexdigest() in FORBIDDEN_TERM_HASHES}
            self.assertFalse(hits, f"forbidden name in {path.name}")

    def test_no_local_tool_settings_are_published(self):
        names = {p.relative_to(ROOT).parts[0] for p in tracked_files()}
        self.assertNotIn(".claude", names)


if __name__ == "__main__":
    unittest.main()
