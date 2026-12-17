import json
import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.chronicles import collect, write_reader, Chapter, NOTICE, CROWN_BLOCK, SPARK, FOUNDER_MESSAGE, SPARK_HEADER, parse_journal


class ChroniclesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Chronicles test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("commit", "--allow-empty", "-m", "Initial")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args],
                                       stderr=subprocess.DEVNULL).decode().strip()

    def journal(self, app, title, body="A story.", append=False):
        path = self.root / "apps" / app / "JOURNAL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"# {title}\n\n{NOTICE}\n\n{body}\n"
        if append:
            text = path.read_text(encoding="utf-8") + f"\n# {title}\n\n{body}\n"
        path.write_text(text, encoding="utf-8")
        self.git("add", str(path))

    def commit(self, title):
        self.git("commit", "-m", title)
        return self.git("rev-parse", "HEAD")

    def test_empty_and_example_ignored(self):
        fixture = self.root / "examples" / "sample"
        fixture.mkdir(parents=True)
        (fixture / "JOURNAL.md").write_text(f"# Example\n\n{NOTICE}\n\nNever canon.\n")
        self.git("add", ".")
        self.commit("Example")
        head, chapters = collect(self.root, "HEAD")
        self.assertEqual(chapters, [])
        out = self.root / "reader"
        write_reader(out, head, chapters)
        self.assertIn("No accepted chapters", (out / "index.html").read_text())

    def test_first_parent_order_and_updates(self):
        self.journal("zzz", "First")
        first = self.commit("Accept zzz")
        self.git("checkout", "-b", "draft-app")
        self.journal("aaa", "Draft title")
        self.commit("Draft")
        self.journal("aaa", "Second")
        self.commit("Final candidate")
        self.git("checkout", "main")
        self.git("merge", "--no-ff", "draft-app", "-m", "Accept aaa")
        second = self.git("rev-parse", "HEAD")
        self.journal("zzz", "Third", append=True)
        third = self.commit("Accept zzz update")
        head, chapters = collect(self.root, "main")
        self.assertEqual(head, third)
        self.assertEqual([x.title for x in chapters], ["First", "Second", "Third"])
        self.assertEqual([x.commit for x in chapters], [first, second, third])
        self.assertEqual([x.ordinal for x in chapters], [1, 1, 2])
        out = self.root / "reader"
        write_reader(out, head, chapters)
        index = json.loads((out / "index.json").read_text())
        self.assertEqual([x["page"] for x in index["chapters"]],
                         ["zzz-1.html", "aaa-1.html", "zzz-2.html"])
        middle = (out / "aaa-1.html").read_text()
        self.assertIn('rel="prev" href="zzz-1.html"', middle)
        self.assertIn('rel="next" href="zzz-2.html"', middle)
        with self.assertRaises(FileExistsError):
            write_reader(out, head, chapters)

    def test_unmerged_and_same_commit_ties(self):
        self.journal("zzz", "Z")
        self.journal("aaa", "A")
        shared = self.commit("Simultaneous acceptance")
        self.git("checkout", "-b", "unmerged")
        self.journal("bbb", "Not accepted")
        self.commit("Unmerged")
        _, chapters = collect(self.root, "main")
        self.assertEqual([x.title for x in chapters], ["A", "Z"])
        self.assertEqual([x.commit for x in chapters], [shared, shared])

    def test_shallow_history_rejected(self):
        self.journal("aaa", "First")
        self.commit("Accept")
        shallow = self.root / "shallow"
        subprocess.check_call(["git", "clone", "--depth=1", self.root.as_uri(), str(shallow)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with self.assertRaisesRegex(ValueError, "Complete Git history required"):
            collect(shallow, "HEAD")

    def test_removed_app_not_resurrected(self):
        self.journal("aaa", "Removed")
        self.commit("Accept")
        self.journal("bbb", "Retained")
        self.commit("Accept second")
        self.git("rm", "apps/aaa/JOURNAL.md")
        self.commit("Remove")
        self.assertEqual([c.title for c in collect(self.root, "HEAD")[1]], ["Retained"])
        self.journal("aaa", "New beginning")
        self.commit("Re-add")
        self.assertEqual([c.title for c in collect(self.root, "HEAD")[1]],
                         ["Retained", "New beginning"])

    def test_rewrite_rejected(self):
        self.journal("aaa", "Original")
        self.commit("Accept")
        self.journal("aaa", "Rewritten")
        self.commit("Rewrite")
        with self.assertRaisesRegex(ValueError, "accepted chapter rewritten"):
            collect(self.root, "HEAD")

    def test_append_to_previous_prose_rejected(self):
        self.journal("aaa", "Original")
        self.commit("Accept")
        path = self.root / "apps/aaa/JOURNAL.md"
        with path.open("a") as f:
            f.write("Changed the prior ending.\n")
        self.git("add", str(path))
        self.commit("Append without new chapter")
        with self.assertRaisesRegex(ValueError, "accepted chapter rewritten"):
            collect(self.root, "HEAD")

    def test_spark_is_exact_and_reader_draws_it_once_on_every_page(self):
        self.assertEqual(hashlib.sha256(SPARK.encode('ascii')).hexdigest(),
                         '86ac0e752872564da0e61d526ef52cc4face09846179e19ab33998011744542c')
        rows = SPARK.splitlines()
        self.assertEqual(len(rows), 58)
        self.assertEqual(max(map(len, rows)), 58)
        self.assertTrue(all(set(row) <= {"#", " "} for row in rows))
        first = SPARK_HEADER + "# First\n\n" + NOTICE + "\n\nHello.\n"
        second = "\n" + SPARK_HEADER + "# Second\n\n**Level 2.**\n\n---\n\n*Quiet.*\n"
        self.assertEqual(parse_journal((first + second).encode(), require_crown=True),
                         [("First", "Hello."), ("Second", "**Level 2.**\n\n---\n\n*Quiet.*")])
        out = self.root / "reader"
        write_reader(out, "0" * 40, [Chapter("aaa", 1, "Second",
                     "**Level 2.**\n\n---\n\n*Quiet.*", "0" * 40)])
        for page in [out / "index.html", out / "aaa-1.html"]:
            html = page.read_text()
            self.assertEqual(html.count(SPARK), 1)
            self.assertLess(html.index("<h1>"), html.index('class="founder"'))
            self.assertLess(html.index('class="founder"'), html.index(SPARK))
            self.assertEqual(html.count('<img class="crown"'), 1)
            self.assertIn("data:image/svg+xml;base64,", html)
            from html import escape
            for line in FOUNDER_MESSAGE.splitlines():
                if line:
                    self.assertEqual(html.count(escape(line)), 1)
        html = (out / "aaa-1.html").read_text()
        self.assertIn("<strong>Level 2.</strong>", html)
        self.assertIn("<hr>", html)
        self.assertIn("<em>Quiet.</em>", html)

    def test_founder_signature_integrity_and_legacy_history(self):
        self.assertEqual(hashlib.sha256(FOUNDER_MESSAGE.encode("utf-8")).hexdigest(),
                         "85a657c2d2dbd46b6402c91f081327094c2f1b5e5dcf3599f85e6b129bbfd937")
        legacy = CROWN_BLOCK + "# Before\n\n" + NOTICE + "\n\nAn older story.\n"
        new = "\n" + SPARK_HEADER + "# After\n\nA new story.\n"
        self.assertEqual(parse_journal((legacy + new).encode()),
                         [("Before", "An older story."), ("After", "A new story.")])
        with self.assertRaisesRegex(ValueError, "FOUNDER_MESSAGE"):
            parse_journal(legacy.encode(), require_crown=True)

    def test_reader_escapes_all_contributed_text(self):
        out = self.root / "reader"
        write_reader(out, "0" * 40, [Chapter("aaa", 1, '<img src=x onerror=alert(1)>',
                     '<script>alert(1)</script> & hello', "0" * 40)])
        result = (out / "aaa-1.html").read_text()
        self.assertIn("&lt;script&gt;", result)
        self.assertIn("&lt;img", result)
        self.assertNotIn("<script>", result)
        self.assertEqual(result.count("<img"), 1)  # fixed, pinned crown only
        self.assertIn("default-src", result)


if __name__ == "__main__":
    unittest.main()
