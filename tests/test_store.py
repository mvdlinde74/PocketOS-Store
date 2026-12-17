import json
from pathlib import Path
import shutil
import tempfile
import unittest

from tools import store, portable
from tools.chronicles import CROWN_BLOCK, SPARK_HEADER, FOUNDER_MESSAGE

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.app = self.root / "lab-tap-grid"
        shutil.copytree(store.ROOT / "examples" / "lab-tap-grid", self.app)

    def test_build_real_runner_and_license(self):
        template = store.load_template()
        output = self.root / "out"
        info = store.build_app(self.app, output, template)
        html = (output / info["preview"]).read_bytes()
        self.assertEqual(info["sha256"], store.digest(html))
        before, body = template.split(store.BEGIN)
        _, after = body.split(store.END)
        installed = (output / info["installed_preview"]).read_bytes()
        self.assertEqual(info["installed_preview_sha256"], store.digest(installed))
        self.assertIn(store.BEGIN, installed)
        self.assertIn(b'NOT STARTED', installed)
        self.assertIn(b'Boot timed out', installed)
        self.assertIn(b'NOT STARTED', html)
        self.assertIn(b'JavaScript has not started', html)
        self.assertIn(b'<meta charset="utf-8">', html)
        self.assertIn(b"MIT License", html)
        self.assertIn(b"RAITH runtime license", html)
        self.assertIn(store.END + after, installed)
        self.assertTrue(html.startswith(b"<!doctype html>"))
        self.assertIn(b"Portable test transport", html)
        self.assertIn(b"ATUM runtime license", html)
        self.assertIn(b"refreshInput()", html)
        source = (self.app / "app.js").read_bytes().rstrip(b"\r\n") + b"\n"
        self.assertEqual(html.split(store.BEGIN)[1].split(store.END)[0], source)
        self.assertEqual(installed.split(store.BEGIN)[1].split(store.END)[0], source)
        presenter_start = b"function present(){"
        presenter_end = b"let last=performance.now()"
        self.assertEqual(html.split(presenter_start)[1].split(presenter_end)[0], installed.split(presenter_start)[1].split(presenter_end)[0])
        self.assertIn(b"const app =", html)
        journal = (output / info["journal"]).read_bytes()
        self.assertEqual(journal, (self.app / "JOURNAL.md").read_bytes())
        self.assertEqual(info["journal_sha256"], store.digest(journal))
        self.assertEqual((output / info["journal_text"]).read_bytes(), journal)
        reader = (output / info["reader"]).read_text()
        self.assertLess(reader.index("<h1>"), reader.index('class="founder"'))
        self.assertNotIn("<script>", reader)
        story = (output / info["story_text"]).read_text()
        self.assertNotIn(CROWN_BLOCK, story)
        self.assertLess(story.index("The PocketOS Chronicles"), story.index(FOUNDER_MESSAGE))
        self.assertIn(b'id="story"', html)
        metadata = json.loads((output / info["id"] / "preview.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["build_status"], "assembled-syntax-checked")
        self.assertEqual(metadata["runtime_execution"], "not-run")
        self.assertEqual(metadata["sha256"], info["sha256"])
        self.assertFalse(metadata["runtime"]["runtime_install_required"])
        self.assertEqual(metadata["runtime"]["raith_sha256"], portable.RAITH_SHA256)
        self.assertTrue((output / info["id"] / "README.txt").is_file())
        self.assertTrue((output / info["id"] / "RAITH-LICENSE").is_file())
        self.assertTrue((output / info["id"] / "ATUM-LICENSE").is_file())
        self.assertTrue((output / info["id"] / "LICENSE").is_file())

    def test_pinned_payload(self):
        stage0, raith = portable.load_payload()
        self.assertEqual(len(stage0), 67)
        self.assertEqual(len(raith), 57806)
        self.assertEqual(portable.sha256(stage0), portable.STAGE0_SHA256)
        self.assertEqual(portable.sha256(raith), portable.RAITH_SHA256)

    def test_corrupt_payload_rejected(self):
        vendor = self.root / "vendor"
        shutil.copytree(store.ROOT / "vendor", vendor)
        bad = vendor / "raith-crown.gz.b64"
        data = bad.read_bytes()
        bad.write_bytes(b"A" + data[1:])
        with self.assertRaisesRegex(ValueError, "payload integrity mismatch"):
            portable.load_payload(vendor)

    def test_corrupt_stage0_rejected(self):
        vendor = self.root / "vendor"
        shutil.copytree(store.ROOT / "vendor", vendor)
        path = vendor / "atum-stage0.json"
        data = json.loads(path.read_text())
        data[0] = 1
        path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "stage0 integrity mismatch"):
            portable.load_payload(vendor)

    def test_missing_transport_anchor_rejected(self):
        template = store.load_template().replace(b"e.llm_keys(mask)}", b"e.llm_keys(mask);}")
        with self.assertRaisesRegex(ValueError, "transport anchor"):
            portable.render_template(template)

    def test_reject_id_mismatch(self):
        path = self.app / "app.json"
        m = json.loads(path.read_text())
        m["id"] = "../unsafe"
        path.write_text(json.dumps(m))
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_reject_script_boundary(self):
        (self.app / "app.js").write_text("</ScRiPt><script>alert(1)</script>")
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_reject_extra_files(self):
        (self.app / "secret.txt").write_text("extra")
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_reject_missing_journal(self):
        (self.app / "JOURNAL.md").unlink()
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_reject_journal_without_notice(self):
        (self.app / "JOURNAL.md").write_text("# Chapter\nReal result: green\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_reject_active_journal_markup(self):
        (self.app / "JOURNAL.md").write_text(SPARK_HEADER + "# Chapter\n" + store.JOURNAL_NOTICE + "\n<img src=x>\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_reject_oversized_journal(self):
        (self.app / "JOURNAL.md").write_text("# Chapter\n" + store.JOURNAL_NOTICE + "\n" + "x" * store.JOURNAL_MAX_BYTES, encoding="utf-8")
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_exact_crown_required_for_every_chapter(self):
        path = self.app / "JOURNAL.md"
        original = path.read_text(encoding="utf-8")
        self.assertTrue(original.startswith(SPARK_HEADER))
        path.write_text(original[len(SPARK_HEADER):], encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "exact SPARK"):
            store.read_app(self.app)
        path.write_text(original + "\n# Next\n\nNew scene.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "exact SPARK"):
            store.read_app(self.app)
        path.write_text(original + "\n" + SPARK_HEADER + "# Next\n\nNew scene.\n", encoding="utf-8")
        store.read_app(self.app)
        path.write_text(original.replace("#", " ", 1), encoding="utf-8")
        with self.assertRaises(ValueError):
            store.read_app(self.app)

    def test_founder_message_is_mandatory_and_exact(self):
        path = self.app / "JOURNAL.md"
        original = path.read_text(encoding="utf-8")
        for changed in (
            original.replace(SPARK_HEADER, CROWN_BLOCK, 1),
            original.replace(FOUNDER_MESSAGE, FOUNDER_MESSAGE.replace("personal!", "different!"), 1),
            original + "\n" + CROWN_BLOCK + "# Next\n\nNew scene.\n",
        ):
            path.write_text(changed, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "FOUNDER_MESSAGE"):
                store.read_app(self.app)
        path.write_text(original, encoding="utf-8")
        store.read_app(self.app)

    def test_catalogue(self):
        data = store.build_catalog(self.root / "catalogue")
        ids = [app["id"] for app in data["apps"]]
        self.assertEqual(ids, sorted(set(ids)))
        self.assertNotIn("lab-tap-grid", ids)

if __name__ == "__main__":
    unittest.main()
