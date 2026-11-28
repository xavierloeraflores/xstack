import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SYNC = REPO / "skills/xstack-sync/scripts/sync.py"


class SyncTests(unittest.TestCase):
    def test_refresh_preserves_unrelated_skills(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "skills"
            existing = destination / "unslop"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text("old instructions")
            (existing / "obsolete").touch()
            personal = destination / "personal/SKILL.md"
            personal.parent.mkdir()
            personal.write_text("my instructions")
            config = destination / "settings.json"
            config.write_text("{}")

            # Exercise the real clone and install against this local checkout.
            env = dict(os.environ, GIT_CONFIG_COUNT="1",
                       GIT_CONFIG_KEY_0=f"url.{REPO.as_uri()}.insteadOf",
                       GIT_CONFIG_VALUE_0="https://github.com/xavierloeraflores/xstack.git")
            subprocess.run([sys.executable, SYNC, "--dest", destination], env=env, check=True)

            self.assertEqual((existing / "SKILL.md").read_bytes(),
                             (REPO / "skills/unslop/SKILL.md").read_bytes())
            self.assertFalse((existing / "obsolete").exists())
            self.assertTrue((destination / "setup-jev-issue-labeler/SKILL.md").is_file())
            self.assertEqual(personal.read_text(), "my instructions")
            self.assertEqual(config.read_text(), "{}")
