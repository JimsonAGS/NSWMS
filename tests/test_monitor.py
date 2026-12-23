import json
import re
import unittest
from pathlib import Path


class MonitorTests(unittest.TestCase):
    def test_configuration(self):
        for path in Path(".").glob("*.ino"):
            source = path.read_text()
            self.assertNotRegex(source, r'(?m)^\s*(?:#define\s+|const char\*\s+)(?:AUTHOR_PASSWORD|WIFI_PASS|IO_KEY)\b')
            self.assertRegex(source, r'#include "(config|secrets)\.h"')

    def test_feeds(self):
        feeds = {f for p in Path(".").glob("*.ino")
                 for f in re.findall(r'io\.feed\("([^"]+)"\)', p.read_text())}
        self.assertEqual(len(feeds), 6)
        for feed in feeds:
            self.assertIn('"' + feed + '"', Path("README.md").read_text())

    def test_camera(self):
        self.assertIn('/cam-lo.jpg', Path("objectdetection.ino").read_text())
        cells = json.loads(next(Path(".").glob("*.ipynb")).read_text())["cells"]
        code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
        self.assertIn("NSWMS_CAMERA_URL", code)
        compile(code, "camera", "exec")
