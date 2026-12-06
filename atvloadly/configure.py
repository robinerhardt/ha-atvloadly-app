#!/usr/bin/env python3
"""Resolve Home Assistant options without rewriting the user's upstream YAML."""
import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import sys

import yaml


def read_supervisor():
    """Use the app's own API, not broad Supervisor privileges."""
    sock = os.getenv("SUPERVISOR_SOCKET")
    token = os.getenv("SUPERVISOR_TOKEN") or os.getenv("HASSIO_TOKEN")
    if not sock and not token:
        return None, None
    clients = []
    if sock:
        clients.append((["--unix-socket", sock], "http://localhost/v2/apps/self"))
    if token:
        clients.append((["-H", "Authorization: Bearer " + token], "http://supervisor/addons/self"))
    for args, base in clients:
        try:
            def request(path, payload=None):
                cmd = ["curl", "--noproxy", "*", "--silent", "--show-error", "--fail",
                       "--connect-timeout", "3", "--max-time", "10", *args]
                if payload is not None:
                    cmd += ["-H", "Content-Type: application/json", "-X", "POST",
                            "--data-binary", json.dumps(payload)]
                # Avoid printing response bodies or authentication credentials on failures.
                response = json.loads(subprocess.check_output(
                    [*cmd, base + path], stderr=subprocess.DEVNULL
                ))
                if response.get("result") != "ok":
                    raise RuntimeError("Supervisor rejected the request")
                return response.get("data")

            data = request("/info")
            if not isinstance(data, dict):
                raise ValueError("Invalid app information")
            # Bind the successful client for the optional one-time migration.
            def save(options, request=request):
                request("/options", {"options": options})
            return data, save
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
            continue
    raise RuntimeError("Cannot read this app's Supervisor network configuration")


def valid_port(value):
    if isinstance(value, bool):
        raise ValueError("Invalid web interface port")
    if isinstance(value, str) and value.isascii() and value.isdecimal():
        value = int(value)
    if not isinstance(value, int) or not 1 <= value <= 65535:
        raise ValueError("Set a valid, enabled Web UI port (1–65535) in Home Assistant Network")
    return value


def resolve_options(config, raw, disk, first_upgrade):
    """Preserve old choices on upgrade, then use the two new UI settings."""
    options = dict(disk)
    options.update(raw)
    discovery = options.get("automatic_discovery", True)
    log_level = options.get("log_level", "info")
    if not isinstance(discovery, bool) or log_level not in ("info", "debug", "trace"):
        raise ValueError("Invalid automatic discovery or log level option")
    old = options.get("zeroconf")
    if old is not None and old not in ("config", "enabled", "disabled"):
        raise ValueError("Invalid legacy discovery option")
    migrating = old is not None or first_upgrade
    if migrating:
        old_discovery = config.get("zeroconf", True)
        if not isinstance(old_discovery, bool):
            raise ValueError("Existing zeroconf YAML setting must be a boolean")
        if old in ("enabled", "disabled"):
            old_discovery = old == "enabled"
        # Non-default new UI values take precedence. Default values are ambiguous
        # on upgrade; retain previously selected settings instead of resetting them.
        if discovery is True:
            discovery = old_discovery
        old_level = config.get("log", {}).get("level", "info")
        if log_level == "info" and old_level in ("debug", "trace"):
            log_level = old_level
    return {"automatic_discovery": discovery, "log_level": log_level}, migrating


def configure(existing_config=False):
    data_dir = Path("/data")
    config_path = Path("/config/config.yaml")
    runtime = Path("/run/atvloadly")
    runtime.mkdir(parents=True, exist_ok=True)
    config = yaml.safe_load(config_path.read_text()) or {}
    if not isinstance(config, dict):
        raise ValueError("The upstream config must contain a YAML mapping")
    options_path = data_dir / "options.json"
    disk = json.loads(options_path.read_text()) if options_path.exists() else {}
    if not isinstance(disk, dict):
        raise ValueError("Invalid Home Assistant options")
    info, save = read_supervisor()
    raw = info.get("options", {}) if info is not None else {}
    if not isinstance(raw, dict):
        raise ValueError("Invalid Supervisor options")
    if info is not None:
        network = info.get("network")
        if not isinstance(network, dict) or "5533/tcp" not in network:
            raise ValueError("The Supervisor did not return the configured web interface port")
        port = valid_port(network["5533/tcp"])
    else:
        port = valid_port(os.getenv("SERVICE_PORT", "5533"))

    marker = data_dir / ".ha-options-v4"
    options, migrating = resolve_options(config, raw, disk, existing_config and not marker.exists())
    if migrating and save is not None:
        # Only migrate the two wrapper-owned settings. The public YAML and all
        # credential/runtime files are untouched. A failed migration is not ignored.
        if "zeroconf" in raw or any(raw.get(k) != v for k, v in options.items()):
            save(options)
    marker.touch()

    # Supply an ephemeral copy to upstream; keep the editable original intact.
    config["zeroconf"] = options["automatic_discovery"]
    log = config.setdefault("log", {})
    if not isinstance(log, dict):
        raise ValueError("The upstream log config must contain a YAML mapping")
    log["level"] = options["log_level"]
    server = config.get("server", {})
    if not isinstance(server, dict):
        raise ValueError("The upstream server config must contain a YAML mapping")
    addr = server.get("listen_addr", "0.0.0.0")
    if not isinstance(addr, str):
        raise ValueError("The upstream listen address must be a string")
    health_host = {"": "127.0.0.1", "0.0.0.0": "127.0.0.1", "[::]": "::1", "::": "::1"}.get(addr, addr.strip("[]"))
    target = runtime / "config.yaml"
    target.write_text(yaml.safe_dump(config, sort_keys=False))
    target.chmod(0o600)
    (runtime / "health.json").write_text(json.dumps({"host": health_host, "port": port}))
    print(f"[atvloadly-app] Log level: {options['log_level']}", file=sys.stderr)
    print(port, str(options["automatic_discovery"]).lower())


def healthcheck():
    data = json.loads(Path("/run/atvloadly/health.json").read_text())
    with socket.create_connection((data["host"], valid_port(data["port"])), timeout=3):
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--healthcheck", action="store_true")
    parser.add_argument("--existing-config", action="store_true")
    args = parser.parse_args()
    try:
        if args.healthcheck:
            healthcheck()
        else:
            configure(args.existing_config)
    except Exception as exc:
        # Do not log YAML contents, secrets, or subprocess arguments.
        print("[atvloadly-app] Configuration or health check failed: " +
              (str(exc) if isinstance(exc, (ValueError, RuntimeError)) and
               not isinstance(exc, json.JSONDecodeError) else type(exc).__name__),
              file=sys.stderr)
        sys.exit(1)
