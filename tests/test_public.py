import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts import build_wiki as wiki


class PublicWikiTest(unittest.TestCase):
    def test_default_build_never_lists_private_repos(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(wiki, "gh", return_value="[]") as gh, \
                    patch("sys.argv", ["build", "--out", tmp]), self.assertRaises(SystemExit):
                old = Path(tmp) / "projects" / "old.md"
                old.parent.mkdir()
                old.write_text("manual")
                wiki.main()
            self.assertEqual(old.read_text(), "manual")
            self.assertEqual(gh.call_args.args[0][0], "api")

    def test_private_internal_and_unknown_do_not_pass(self):
        rows = [{"private": True}, {}, {"private": False, "visibility": "internal"},
                {"private": False, "fork": True}]
        pub = {"private": False, "name": "demo", "full_name": "owner/demo"}
        with patch.object(wiki, "gh", return_value=json.dumps(rows) + "\n" + json.dumps([pub])):
            self.assertEqual([r["name"] for r in wiki.fetch_public_repos("owner")], ["demo"])
