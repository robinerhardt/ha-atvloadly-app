import importlib.util
import os
from unittest import TestCase, main, mock

spec = importlib.util.spec_from_file_location("configure", "/configure.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class SettingsTests(TestCase):
    def test_defaults(self):
        self.assertEqual(m.resolve_options({}, {}, {}, False), ({"automatic_discovery": True, "log_level": "info"}, False))

    def test_legacy_modes(self):
        for old, expected in (("config", False), ("enabled", True), ("disabled", False)):
            with self.subTest(old=old):
                self.assertEqual(m.resolve_options({"zeroconf": False, "log": {"level": "trace"}}, {"zeroconf": old, "automatic_discovery": True, "log_level": "info"}, {}, True)[0], {"automatic_discovery": expected, "log_level": "trace"})

    def test_explicit_new_options(self):
        self.assertEqual(m.resolve_options({"zeroconf": True, "log": {"level": "trace"}}, {"automatic_discovery": False, "log_level": "debug"}, {}, True)[0], {"automatic_discovery": False, "log_level": "debug"})
        self.assertEqual(m.resolve_options({"zeroconf": False}, {"automatic_discovery": True, "log_level": "info"}, {}, False)[0]["automatic_discovery"], True)

    def test_ports(self):
        self.assertEqual(m.valid_port(15533), 15533)
        self.assertEqual(m.valid_port("5533"), 5533)
        for port in (None, False, 0, 65536, 1.5, "invalid"):
            with self.subTest(port=port), self.assertRaises(ValueError):
                m.valid_port(port)

    @mock.patch.dict(os.environ, {"SUPERVISOR_SOCKET": "/tmp/supervisor.sock"}, clear=True)
    @mock.patch.object(m.subprocess, "check_output")
    def test_supervisor_self_api(self, run):
        run.side_effect = [b'{"result":"ok","data":{"network":{"5533/tcp":15533},"options":{"zeroconf":"disabled"}}}', b'{"result":"ok","data":{}}']
        info, save = m.read_supervisor()
        self.assertEqual(info["network"]["5533/tcp"], 15533)
        self.assertIn("http://localhost/v2/apps/self/info", run.call_args.args[0])
        save({"automatic_discovery": False, "log_level": "info"})
        self.assertIn("http://localhost/v2/apps/self/options", run.call_args.args[0])

    @mock.patch.dict(os.environ, {"SUPERVISOR_TOKEN": "dummy"}, clear=True)
    @mock.patch.object(m.subprocess, "check_output", side_effect=m.subprocess.CalledProcessError(22, "curl"))
    def test_no_silent_fallback(self, run):
        with self.assertRaises(RuntimeError):
            m.read_supervisor()

if __name__ == "__main__":
    main()
