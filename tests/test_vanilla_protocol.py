import re
import tempfile
import shutil
import unittest
from pathlib import Path
from tools import store, vanilla_protocol
from tools.chronicles import SPARK_HEADER, NOTICE

class VanillaProtocolTests(unittest.TestCase):
    def test_generated_document_is_current_and_complete(self):
        actual = (store.ROOT / "llms.txt").read_bytes()
        self.assertEqual(actual, vanilla_protocol.render())
        self.assertTrue(actual.endswith(b"END POCKETOS VANILLA V1\n"))
        self.assertLessEqual(len(actual), 14000)
        self.assertIn(b"https://vincentteuben.github.io/PocketOS/create/#app=", actual)

    def test_embedded_archival_header_and_license_are_exact(self):
        text = vanilla_protocol.render().decode()
        header = text.split("BEGIN ARCHIVAL HEADER\n", 1)[1].split("END ARCHIVAL HEADER\n", 1)[0]
        self.assertEqual(header, SPARK_HEADER)
        license_text = text.split("BEGIN MIT LICENSE\n", 1)[1].split("END MIT LICENSE\n", 1)[0]
        self.assertEqual(license_text, (store.ROOT / "LICENSE").read_text())
        with tempfile.TemporaryDirectory() as td:
            app = Path(td) / "lab-tap-grid"
            shutil.copytree(store.ROOT / "examples/lab-tap-grid", app)
            (app / "JOURNAL.md").write_text(header + "# A test chapter\n\n" + NOTICE +
                "\n\nThe office kettle was missing. Frank found it.\n")
            (app / "LICENSE").write_text(license_text)
            store.read_app(app)

    def test_api_matches_the_pinned_runner(self):
        text = vanilla_protocol.render().decode()
        block = store.load_template().decode().split("const gpu=Object.freeze({",1)[1].split("});",1)[0]
        # width and height are on the same line in the original runner.
        names = set(re.findall(r"(?:^|,)\s*(\w+):", block, re.M))
        # nested object literals (contacts) are not top-level API members.
        names = {"width", "height"} | set(re.findall(r"^\s*(\w+):", block, re.M))
        documented = set(re.findall(r"gpu\.(\w+)", text))
        self.assertEqual(names, documented)

