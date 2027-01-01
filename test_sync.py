import io
import json
import os
import runpy
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).with_name("sync_descriptions.py")
README = (
    "- **ok**: <!-- desc:ok -->old<!-- /desc --> *(Python)*\n"
    "- **gone**: <!-- desc:gone -->x<!-- /desc -->\n"
    "- **old**: <!-- desc:old -->x<!-- /desc -->\n"
)


def fake_urlopen(request, timeout=0):
    repo = request.full_url.rsplit("/", 1)[1]
    if repo == "gone":
        raise urllib.error.HTTPError(request.full_url, 404, "Not Found", {}, None)
    body = {"description": "New <thing>", "archived": repo == "old"}
    return io.BytesIO(json.dumps(body).encode())


class SyncTest(unittest.TestCase):
    def run_script(self, readme):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = os.getcwd()
            os.chdir(tmp)
            try:
                Path("README.md").write_text(readme, encoding="utf-8")
                with mock.patch("urllib.request.urlopen", fake_urlopen), mock.patch.dict(
                    os.environ, {"GH_TOKEN": "x"}
                ):
                    runpy.run_path(str(SCRIPT))
                return Path("README.md").read_text(encoding="utf-8")
            finally:
                os.chdir(cwd)

    def test_updates_and_removes_deleted_and_archived(self):
        self.assertEqual(
            self.run_script(README),
            "- **ok**: <!-- desc:ok -->New &lt;thing&gt;.<!-- /desc --> *(Python)*\n",
        )

    def test_all_removed_fails(self):
        with self.assertRaises(SystemExit):
            self.run_script(README.split("\n", 1)[1])


if __name__ == "__main__":
    unittest.main()
