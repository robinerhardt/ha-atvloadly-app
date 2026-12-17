# atvloadly for Home Assistant

<p align="center">
  <img src="atvloadly/logo.png" alt="atvloadly logo" width="180">
</p>

[![Release](https://img.shields.io/github/v/release/robinerhardt/ha-atvloadly-app?label=app%20release)](https://github.com/robinerhardt/ha-atvloadly-app/releases/latest)
[![Validate](https://github.com/robinerhardt/ha-atvloadly-app/actions/workflows/validate.yml/badge.svg)](https://github.com/robinerhardt/ha-atvloadly-app/actions/workflows/validate.yml)
[![Home Assistant OS](https://img.shields.io/badge/Home%20Assistant-OS-blue?logo=homeassistant)](https://www.home-assistant.io/)
[![Architectures](https://img.shields.io/badge/architecture-amd64%20%7C%20aarch64-blue)](#compatibility)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue)](LICENSE)

Sideload and refresh tvOS apps from your Home Assistant server. This unofficial community app packages [atvloadly by bitxeno](https://github.com/bitxeno/atvloadly) for Home Assistant OS. It is an independent wrapper, not the upstream atvloadly application or an official Home Assistant integration.

## Highlights

- Discover and pair Apple TV devices on your local network via Bonjour/mDNS.
- Install IPA files and automatically refresh eligible Apple ID-signed apps.
- Use multiple Apple accounts or your own signing certificate; track GitHub releases and AltStore sources (upstream features).
- Keep application data and signing credentials across app updates.
- Run on ARM64 or AMD64 with private D-Bus and Avahi discovery services.
- Receive upstream container updates through automated maintenance.

> [!IMPORTANT]
> The app is experimental. Its web UI and API have no authentication of their own. Keep the configured web port (default 5533) restricted to trusted local clients; never expose it directly to the internet. Use only apps you are entitled to install.

## Compatibility

| Requirement | Supported |
|---|---|
| Home Assistant OS | Yes |
| Home Assistant Supervised | Expected to work, but not the primary target |
| Home Assistant Container or Core | No app support |
| Raspberry Pi 4/5 with 64-bit Home Assistant OS (`aarch64`) | Yes |
| 64-bit Intel/AMD systems (`amd64`) | Yes |
| 32-bit Raspberry Pi systems (`armv7`) | No |

## Install

### One-click installation

[![Open your Home Assistant instance and add this app repository.](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Frobinerhardt%2Fha-atvloadly-app)

After adding the repository:

1. Open **Settings → Apps → Install app**.
2. Select **atvloadly** and choose **Install**.
3. Wait for the local build to finish. The first installation can take several
   minutes.
4. Enable **Start on boot** and, optionally, **Watchdog**.
5. Start the app and select **Open Web UI**.

No changes to Home Assistant's `configuration.yaml` and no Home Assistant
restart are required.

### Manual repository installation

If the button does not work:

1. Open **Settings > Apps > Install app**.
2. Open the three-dot menu and select **Repositories**.
3. Add:

   ```text
   https://github.com/robinerhardt/ha-atvloadly-app
   ```

4. Close the dialog and refresh the app store.
5. Install **atvloadly**.

## Pair your Apple TV

1. On the Apple TV, open **Settings > Remotes and Devices > Remote App and
   Devices** and leave this screen open.
2. Open the atvloadly web interface from the Home Assistant app page. You can
   also use `http://<HOME_ASSISTANT_IP>:5533` (or your selected port).
3. Select the Apple TV and complete the pairing process.
4. Install a compatible tvOS IPA using a dedicated Apple Account (two-factor authentication may be required), or use your own signing certificate and matching tvOS provisioning profile. Upstream does not support app-specific passwords.

For external-certificate signing, automatic refresh is not available; apps expire according to the certificate and profile. See the [upstream certificate guide](https://github.com/bitxeno/atvloadly/blob/v0.8.8/docs/external-certificate.md).

## Configuration and data

The **Configuration** tab exposes two options and a network port:

| Setting | Default | Description |
| --- | --- | --- |
| Automatic device discovery | On | Discover Apple TVs over Bonjour/mDNS. Turn off for manual IP pairing. |
| Log level | `info` | Choose `info`, `debug` or `trace`. The app's own Debug mode can override this. |
| Web interface (Network) | 5533 | Change the actual TCP listening port. The Web UI link and health check follow the selected port. |

Save and restart after changing the settings. Use an unused port (1–65535); the web service cannot be disabled by clearing the port field.

The wrapper migrates old discovery settings and custom log levels from the previous YAML configuration on the first startup. Non-default new options take precedence; after migration the Home Assistant options control discovery and the log level. The editable YAML is not rewritten. Advanced settings (such as `server.listen_addr`, `log.access_log` or Developer Disk Image sources) remain in the YAML file. Storage and signing key paths should normally be left unchanged.

The app creates a user-editable atvloadly configuration file here:

```text
addon_configs/<repository-id>_atvloadly/config.yaml
```

For a local app installation, the directory is named `local_atvloadly`. You
can access it with Samba, Studio Code Server, or an SSH app that exposes the
`addon_configs` directory.

Stop atvloadly before editing the file and start it again afterward. The
default configuration is:

```yaml
server:
  work_dir: /data
log:
  log_file: /data/app.log
```

Credentials, certificates, pairing information, IPA files, the database, and
logs remain in the private `/data` directory. Home Assistant normally retains this data during updates and includes it in app backups. Keep backups private: they may contain credentials, signing keys and pairing data. Uninstalling or changing the repository URL can affect the app identity and data; back up before doing either.

## Updates and backups

Home Assistant shows an update when a new app version is available. Before
updating:

1. Create a Home Assistant app backup.
2. Open **Settings > Apps > atvloadly**.
3. Select **Update**.

If an update is not shown, open the app store's three-dot menu, select **Check
for updates**, and refresh the page.

Versions use the format `<atvloadly-version>-<app-revision>`. For example:

- `0.8.8-1` is the first app release based on atvloadly 0.8.8.
- `0.8.8-2` is a follow-up change to the Home Assistant wrapper.

See the [atvloadly changelog](https://github.com/bitxeno/atvloadly/releases)
for the actual upstream changes, or the
[Home Assistant app releases](https://github.com/robinerhardt/ha-atvloadly-app/releases)
for wrapper-specific changes.

## Troubleshooting

### The repository or app does not appear

Open the app store's three-dot menu, select **Check for updates**, and refresh
the browser. Also verify that the repository URL was entered without an extra
path or trailing filename.

### The Apple TV is not discovered

- Keep **Remote App and Devices** open on the Apple TV while pairing.
- Confirm that Home Assistant and the Apple TV are on the same LAN or VLAN.
- Make sure multicast DNS traffic on UDP port 5353 is not blocked.
- If VLAN firewall rules are in use, allow Home Assistant to reach the dynamic
  TCP ports advertised by the Apple TV.
- Restart the atvloadly app and check its log from the Home Assistant app page.

### The web interface does not open

- Try the configured port directly, e.g. `http://<HOME_ASSISTANT_IP>:5533`.
- Confirm that the configured TCP port is reachable from your trusted local network.
- Check the Home Assistant app log for startup errors.

More detailed operating notes are available in
[atvloadly/DOCS.md](atvloadly/DOCS.md).

## Security

atvloadly does not provide Home Assistant authentication. Never forward TCP
the configured port to the internet and do not expose it through an unauthenticated
reverse proxy.

The upstream project also contains an unauthenticated `/ws/tty` endpoint. This
wrapper blocks the shell process used by that endpoint while keeping the
remaining atvloadly UI and API available on the local network.

Using a separate Apple Account for atvloadly is strongly recommended. Treat the MCP endpoint as sensitive too: it can install or refresh apps. The shell mitigation does not provide authentication or guarantee that other upstream endpoints are secure.

## Advanced installation: local app

Use this method only if the repository cannot be added through the Home
Assistant app store:

1. Download this repository as a ZIP and extract it on your computer.
2. Install the **Samba share** app or another app that provides access to the
   Home Assistant app directory.
3. Copy only the extracted `atvloadly` directory to
   `/addons/atvloadly` on Home Assistant OS. The Samba share is named
   `local_apps` in current Home Assistant versions and `addons` in older
   versions.
4. Open **Settings > Apps > Install app** and select **Check for updates** or
   **Reload** from the three-dot menu.
5. Install **atvloadly** from **Local apps**, then enable **Start on boot** and
   start it.

## Technical details

The wrapper uses a native Docker TCP health check on the selected listening address and port. Home Assistant's optional Watchdog can restart an unhealthy app; upstream expired signing status does not cause a restart. Security settings not explicitly requested in the app manifest retain Supervisor defaults.


### Network and ports

- **TCP 5533 (configurable):** web UI, API, WebSockets, and MCP endpoint.
- **UDP 5353:** Avahi mDNS/Bonjour discovery through host networking.
- **Dynamic Apple TV ports:** discovered through Bonjour and contacted directly
  by atvloadly.

### Permissions

| Setting | Value | Why it is needed |
|---|---:|---|
| `host_network` | `true` | Allows reliable Bonjour/mDNS multicast discovery and direct Apple TV connections. |
| `host_dbus` | `false` | The app uses its own private D-Bus and Avahi services instead of accessing the host D-Bus. |
| `privileged` | `[]` | No additional Linux capabilities are requested. |
| `full_access` | `false` | Docker privileged mode and unrestricted hardware access are not needed. |
| Supervisor, Home Assistant, and Docker APIs | `false` | The app does not need access to these APIs. |
| AppArmor | `true` | Standard container isolation remains enabled. |
| Ingress | `false` | The upstream frontend uses absolute `/api` and `/ws` paths and does not work reliably under an Ingress subpath. |

The upstream Docker example requests `seccomp:unconfined`. The CI startup test uses that setting; the wrapper does not request full access or require disabling Home Assistant protection mode. Supervisor behavior should still be verified on a real HA OS installation. The upstream
`usbmuxd2` process runs with `--nousb`; no USB devices are passed through.

## Automated maintenance

Renovate monitors the pinned `bitxeno/atvloadly` container image. When a new
upstream release is available, it creates one pull request that updates the
image tag, digest, and Home Assistant app version together. Renovate is configured to merge passing atvloadly update pull requests automatically. CI checks version alignment, shell syntax and app metadata, builds the wrapper on native amd64 and arm64 runners and runs a container startup smoke test (health endpoint, config layout and web-terminal mitigation). These checks do not replace testing inside Home Assistant OS or pairing with a physical Apple TV.

When a new app version reaches `main`, GitHub Actions creates a matching
`v<version>` tag and publishes categorized release notes. The exact upstream
image and digest remain pinned in `atvloadly/Dockerfile` to pin the upstream application image; OS package installation can still change over time.

## Acknowledgments and licensing

The Home Assistant wrapper is licensed under [GNU AGPL-3.0-only](LICENSE).
The original application is developed by [bitxeno and contributors](https://github.com/bitxeno/atvloadly),
under its own [AGPL v3 license](https://github.com/bitxeno/atvloadly/blob/master/LICENSE).
Thanks also to the upstream [Impactor](https://github.com/claration/Impactor),
[idevice](https://github.com/jkcoxson/idevice), [usbmuxd2](https://github.com/tihmstar/usbmuxd2)
and Home Assistant communities.

**Source code:** Download the [wrapper release](https://github.com/robinerhardt/ha-atvloadly-app/releases)
matching your installed app version and the [upstream release](https://github.com/bitxeno/atvloadly/releases)
matching its pinned image tag in the [Dockerfile](atvloadly/Dockerfile).
See [third-party notices and corresponding source instructions](atvloadly/THIRD_PARTY_NOTICES.md)
for exact version selection, upstream modifications, container license files
and distribution requirements.

The app icon and logo use the original
[atvloadly v0.8.8 logo](https://github.com/bitxeno/atvloadly/blob/v0.8.8/docs/preview/logo.png),
unchanged, with credit to the upstream project. The software license does not
grant additional trademark rights.

## Project scope

This is an unofficial community wrapper and is not affiliated with Home
Assistant or the upstream atvloadly project. Report wrapper and installation
issues in this repository. Report atvloadly application issues to the
[upstream project](https://github.com/bitxeno/atvloadly/issues).
