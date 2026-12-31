import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import build_wiki as wiki


class PreservationTests(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.out = Path(root.name)
        self.projects = self.out / "projects"
        self.projects.mkdir()
        self.index = self.out / "_data.json"
        self.index.write_text(json.dumps({"owner": wiki.OWNER, "repos": [
            {"name": "old", "page": "projects/old.md"}]}), encoding="utf-8")

    def build(self):
        info = {"private": False, "name": "live", "full_name": wiki.OWNER + "/live"}
        with patch.object(wiki, "gh", side_effect=lambda a: json.dumps([info]) if "--paginate" in a else None), \
                patch("sys.argv", ["build", "--out", str(self.out)]):
            wiki.main()

    def test_unknown_local_page_is_not_managed(self):
        note = self.projects / "notes.md"
        note.write_text("local notes", encoding="utf-8")
        self.build()
        self.assertEqual(note.read_text(), "local notes")

    def test_orphan_with_notes_stops_before_any_writes(self):
        path = self.projects / "old.md"
        path.write_text(f"{wiki.MANUAL_BEGIN}\nKEEP\n{wiki.MANUAL_END}", encoding="utf-8")
        old = self.index.read_bytes()
        with self.assertRaises(SystemExit):
            self.build()
        self.assertEqual(old, self.index.read_bytes())
        self.assertIn("KEEP", path.read_text())
        self.assertFalse((self.projects / "live.md").exists())

    def test_broken_markers_never_overwrite_notes(self):
        path = self.projects / "live.md"
        path.write_text(wiki.MANUAL_BEGIN + "\nKEEP", encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.build()
        self.assertIn("KEEP", path.read_text())

    def test_owner_change_cannot_reuse_existing_notes(self):
        self.index.write_text(json.dumps({"owner": "previous-owner", "repos": []}))
        with self.assertRaises(SystemExit):
            self.build()

    def test_generated_orphan_without_notes_can_be_removed(self):
        old = self.projects / "old.md"
        old.write_text(f"{wiki.MANUAL_BEGIN}\n\n{wiki.MANUAL_END}", encoding="utf-8")
        self.build()
        self.assertFalse(old.exists())
        live = self.projects / "live.md"
        live.write_text(live.read_text(encoding="utf-8").replace(
            wiki.MANUAL_BEGIN, wiki.MANUAL_BEGIN + "\nKEEP"), encoding="utf-8")
        self.build()
        self.assertIn("KEEP", live.read_text(encoding="utf-8"))

    def test_failed_replace_preserves_previous_version(self):
        path = self.out / "README.md"
        path.write_text("old")
        with patch("os.replace", side_effect=OSError("offline failure")), self.assertRaises(OSError):
            wiki.write_if_changed(path, "replacement")
        self.assertEqual(path.read_text(), "old")
        self.assertEqual(sorted(p.name for p in self.out.iterdir()), ["README.md", "_data.json", "projects"])


class MissingIndexTests(unittest.TestCase):
    """输出目录没有 _data.json：归属无从判断，必须 fail-closed，不能按当前账号重写。"""

    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.out = Path(root.name)
        self.projects = self.out / "projects"
        self.projects.mkdir()
        self.index = self.out / "_data.json"

    def build(self):
        info = {"private": False, "name": "live", "full_name": wiki.OWNER + "/live"}
        with patch.object(wiki, "gh", side_effect=lambda a: json.dumps([info]) if "--paginate" in a else None), \
                patch("sys.argv", ["build", "--out", str(self.out)]):
            wiki.main()

    def test_handwritten_page_without_index_is_not_overwritten(self):
        path = self.projects / "live.md"
        path.write_text(
            "# live\n\n> 上一轮/别人写的描述\n\n"
            f"{wiki.MANUAL_BEGIN}\nKEEP 旧账号人工备注\n{wiki.MANUAL_END}\n",
            encoding="utf-8")
        before = path.read_bytes()
        with self.assertRaises(SystemExit) as caught:
            self.build()
        # 页面一字未动，索引也没写出来，报错说清是缺 _data.json
        self.assertEqual(path.read_bytes(), before)
        self.assertIn("KEEP 旧账号人工备注", path.read_text(encoding="utf-8"))
        self.assertFalse(self.index.exists())
        self.assertIn("_data.json", str(caught.exception))

    def test_page_blocked_even_when_manual_region_is_empty(self):
        path = self.projects / "live.md"
        path.write_text(f"{wiki.MANUAL_BEGIN}\n\n{wiki.MANUAL_END}\n", encoding="utf-8")
        with self.assertRaises(SystemExit) as caught:
            self.build()
        self.assertIn("_data.json", str(caught.exception))
        self.assertEqual(path.read_text(encoding="utf-8"),
                         f"{wiki.MANUAL_BEGIN}\n\n{wiki.MANUAL_END}\n")

    def test_empty_directory_without_index_builds_normally(self):
        self.assertEqual(list(self.projects.iterdir()), [])
        self.build()
        index = json.loads(self.index.read_text(encoding="utf-8"))
        self.assertEqual(index["owner"], wiki.OWNER)
        self.assertEqual([row["name"] for row in index["repos"]], ["live"])
        self.assertTrue((self.projects / "live.md").exists())
        # 第二次跑有索引了，页面按 managed 正常接管/刷新
        self.build()
        self.assertIn(wiki.MANUAL_BEGIN, (self.projects / "live.md").read_text(encoding="utf-8"))
