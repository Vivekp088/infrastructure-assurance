import tempfile, unittest
from assurance.restore import Path, check


class Restore(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "data"
        self.root.mkdir()
        self.m = self.root.parent / "manifest"
        for name in ["a", "b"]:
            (self.root / name).write_text("original")
        check("baseline", self.root, self.m)

    def test_clean(self):
        self.assertFalse(any(check("verify", self.root, self.m).values()))

    def test_ambiguous_manifest(self):
        import json
        digest = json.loads(self.m.read_text())["a"]
        self.m.write_text('{"a":"' + "0" * 64 + '","\\u0061":"' + digest + '"}')
        with self.assertRaisesRegex(ValueError, "Duplicate manifest path"):
            check("verify", self.root, self.m)
        for name in ("C:/logs/a", "dir\\a", "../a", "dir//a", "/a", "./a", "a\x00b"):
            with self.subTest(name=name):
                self.m.write_text(json.dumps({name: digest}))
                with self.assertRaisesRegex(ValueError, "relative"):
                    check("verify", self.root, self.m)

    def test_empty_directory_is_outside_file_comparison(self):
        (self.root / "empty").mkdir()
        self.assertFalse(any(check("verify", self.root, self.m).values()))

    def test_diff(self):
        (self.root / "a").unlink()
        (self.root / "b").write_text("edit")
        (self.root / "c").touch()
        self.assertEqual(
            check("verify", self.root, self.m),
            dict(missing=["a"], added=["c"], changed=["b"]),
        )

    def test_guard(self):
        with self.assertRaises(FileExistsError):
            check("baseline", self.root, self.m)
        with self.assertRaises(ValueError):
            check("baseline", self.root, self.root / "m")

    def test_link(self):
        (self.root / "link").symlink_to(self.m)
        with self.assertRaises(ValueError):
            check("verify", self.root, self.m)

    def test_browser_manifest(self):
        import hashlib, json
        digest = hashlib.sha256(b"original").hexdigest().upper()
        self.m.write_text(json.dumps({"a":digest, "b":digest}))
        self.assertFalse(any(check("verify", self.root, self.m).values()))
        for invalid in [{"a":"short"},{"../a":digest}]:
            self.m.write_text(json.dumps(invalid))
            with self.assertRaises(ValueError):
                check("verify", self.root, self.m)
