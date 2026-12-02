import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


CONFIGURE = Path(__file__).resolve().parents[1] / "deploy/office-hours/configure-nginx.py"
spec = importlib.util.spec_from_file_location("configure_nginx", CONFIGURE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ConfigureNginxTests(unittest.TestCase):
    def test_existing_include_still_reloads_changed_snippet(self):
        with tempfile.TemporaryDirectory() as directory:
            vhost = Path(directory) / "site.conf"
            vhost.write_text("server {\n    server_name lukashensel.com;\n"
                             "    include /etc/nginx/snippets/office-hours.conf;\n}\n")
            with patch.object(module, "PATHS", [str(vhost)]), \
                 patch.object(module.subprocess, "run") as run:
                module.main()
            self.assertEqual(vhost.read_text().count(module.INCLUDE), 1)
            run.assert_any_call(["nginx", "-t"], check=True)
            run.assert_any_call(["systemctl", "reload", "nginx"], check=True)


if __name__ == "__main__":
    unittest.main()
