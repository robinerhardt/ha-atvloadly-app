# atvloadly for Home Assistant OS

[![Latest app release](https://img.shields.io/github/v/release/robinerhardt/ha-atvloadly-app?label=app%20release)](https://github.com/robinerhardt/ha-atvloadly-app/releases/latest)
[![Upstream release](https://img.shields.io/github/v/release/bitxeno/atvloadly?label=upstream)](https://github.com/bitxeno/atvloadly/releases)
[![Build and validation](https://github.com/robinerhardt/ha-atvloadly-app/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/robinerhardt/ha-atvloadly-app/actions/workflows/validate.yml)
[![Maintainer](https://img.shields.io/badge/maintainer-robinerhardt-blue)](https://github.com/robinerhardt)
![Supports aarch64](https://img.shields.io/badge/aarch64-yes-green.svg)
![Supports amd64](https://img.shields.io/badge/amd64-yes-green.svg)

[Home Assistant app repository](https://github.com/robinerhardt/ha-atvloadly-app) · [Original atvloadly project](https://github.com/bitxeno/atvloadly) · [Wrapper releases](https://github.com/robinerhardt/ha-atvloadly-app/releases) · [Report an issue](https://github.com/robinerhardt/ha-atvloadly-app/issues)

Release badges refer to the latest published releases, not necessarily the currently installed version.

An unofficial wrapper for [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly). See the [repository documentation](https://github.com/robinerhardt/ha-atvloadly-app) for installation, maintenance, and upstream credits.

This app runs the pinned atvloadly release with a private D-Bus and a
query-only Avahi service. This allows atvloadly to discover Apple TVs on the
same local network through Bonjour/mDNS.

## Usage

1. Start the app and select **Open Web UI**.
2. On the Apple TV, open **Settings > Remotes and Devices > Remote App and
   Devices** and leave this screen open.
3. The Apple TV should appear as an available pairing device in atvloadly.
4. Install a compatible tvOS IPA using a dedicated Apple Account (two-factor authentication may be required), or use an external signing certificate and matching tvOS provisioning profile. External-certificate-signed apps do not refresh automatically.

The web UI is available at `http://<HOME_ASSISTANT_IP>:5533` by default, or your configured port.

## Configuration

In the Home Assistant **Configuration** tab, use the Automatic device discovery switch (on by default) and select the Log level (info, debug or trace). Under Network, choose the web interface port (default 5533). Save and restart after changes. The Web UI link and health check follow the selected port. Do not clear the port; choose an unused TCP port instead.

Previous discovery and custom log-level settings are migrated on first startup; explicit non-default new settings take precedence. The editable upstream YAML is not overwritten. Discovery and log level are controlled by the Home Assistant options after migration. The upstream application's own Debug mode may override the selected log level.

## Configuration file

The editable `config.yaml` is available in Home Assistant's app-specific
`addon_configs` directory. Use Samba, Studio Code Server, or an SSH app that
exposes this directory, then open the folder whose name ends in `_atvloadly`.
For a local installation, the folder is named `local_atvloadly`.

Stop the app before editing `config.yaml` and start it again afterward. Other
runtime data remains in the private app data directory.

## Updates and backups

Create a Home Assistant app backup before updating or uninstalling. Keep backups private because they may contain signing keys, credentials and pairing data. Do not change the repository URL just to rename the project: the app identity and data may be affected.

## Security

- The configured TCP port, including the web UI, API and MCP endpoint, must only be reachable from trusted clients. Do not configure an
  internet-facing port forward.
- atvloadly does not include Home Assistant authentication for its web UI.
- This app prevents the upstream web-terminal endpoint from starting a shell through the bundled mitigation. It does not add authentication to the other endpoints.
- Apple ID data, pairing files, certificates, IPA files, SQLite data, and logs
  are stored in the private `/data` app directory. The private data and public
  app configuration are included in app backups.

## Troubleshooting

If the Apple TV does not appear:

1. Confirm that Home Assistant and the Apple TV are on the same un-routed LAN
   or VLAN.
2. Disable VPNs on the involved devices and reopen the Apple TV pairing screen.
3. Restart both the Apple TV and the app.
4. Check the app log for `Starting private Avahi browser` and entries containing
   `_remotepairing-manual-pairing._tcp`.
5. Confirm that no other service is using the configured TCP port.

Do not enable `full_access` or additional capabilities as a first
troubleshooting step. This app does not require them. Multiple mDNS stacks
can conflict on heavily customized systems; if Avahi cannot start, the app
reports the error in its log and exits cleanly.

## Credits, license and source code

The Home Assistant wrapper is maintained by [Robin Erhardt](https://github.com/robinerhardt)
and licensed under [GNU AGPL-3.0-only](https://github.com/robinerhardt/ha-atvloadly-app/blob/main/LICENSE).
The original atvloadly application is developed by [bitxeno and contributors](https://github.com/bitxeno/atvloadly)
and retains its [AGPL v3 license](https://github.com/bitxeno/atvloadly/blob/master/LICENSE).

Obtain the source free of charge from the [wrapper releases](https://github.com/robinerhardt/ha-atvloadly-app/releases)
and [upstream releases](https://github.com/bitxeno/atvloadly/releases).
Select the wrapper release that matches your installed version; its Dockerfile
records the precise upstream image tag and digest. See
[third-party notices and corresponding source instructions](https://github.com/robinerhardt/ha-atvloadly-app/blob/main/atvloadly/THIRD_PARTY_NOTICES.md)
for details. License and source information is also included in the installed
container under `/usr/share/doc/ha-atvloadly-app/`.

Report upstream application issues to the [original project](https://github.com/bitxeno/atvloadly/issues).
