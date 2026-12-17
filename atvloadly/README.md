# atvloadly

[![Latest app release](https://img.shields.io/github/v/release/robinerhardt/ha-atvloadly-app?label=app%20release)](https://github.com/robinerhardt/ha-atvloadly-app/releases/latest)
[![Upstream release](https://img.shields.io/github/v/release/bitxeno/atvloadly?label=upstream)](https://github.com/bitxeno/atvloadly/releases)
[![Build and validation](https://github.com/robinerhardt/ha-atvloadly-app/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/robinerhardt/ha-atvloadly-app/actions/workflows/validate.yml)
[![Maintainer](https://img.shields.io/badge/maintainer-robinerhardt-blue)](https://github.com/robinerhardt)
![Supports aarch64](https://img.shields.io/badge/aarch64-yes-green.svg)
![Supports amd64](https://img.shields.io/badge/amd64-yes-green.svg)

Sideload and automatically refresh eligible tvOS apps from your Home Assistant server. Pair your Apple TV over the local network and manage apps, signing accounts and certificates using the atvloadly web interface.

This unofficial Home Assistant OS app packages [atvloadly by bitxeno](https://github.com/bitxeno/atvloadly). It is maintained independently by [Robin Erhardt](https://github.com/robinerhardt).

## Project links

- [Home Assistant app repository](https://github.com/robinerhardt/ha-atvloadly-app) — source code, installation and documentation.
- [Original atvloadly project](https://github.com/bitxeno/atvloadly) — upstream features and development.
- [App releases and changelog](https://github.com/robinerhardt/ha-atvloadly-app/releases) — Home Assistant wrapper updates.
- [Report an app issue](https://github.com/robinerhardt/ha-atvloadly-app/issues) — packaging, configuration or startup problems.

## Features

- Local Apple TV discovery using Bonjour/mDNS, with optional manual-IP mode.
- Automatic refresh for eligible Apple Account-signed apps.
- Support for external signing certificates and multiple signing accounts.
- Persistent configuration, pairing and signing data.
- Support for 64-bit ARM and AMD/Intel systems.

## Security

The web interface runs on a configurable TCP port (default 5533) and has no authentication of its own. Restrict it to trusted local clients; never expose it directly to the internet.

See the **Documentation** tab for usage, configuration, backups and troubleshooting. The release badges indicate the latest published versions, not necessarily the version installed on this device.

## License and source code

The Home Assistant wrapper is licensed under [GNU AGPL-3.0-only](https://github.com/robinerhardt/ha-atvloadly-app/blob/main/LICENSE).
The upstream application retains its [AGPL v3 license](https://github.com/bitxeno/atvloadly/blob/master/LICENSE).
Download the [wrapper release](https://github.com/robinerhardt/ha-atvloadly-app/releases) matching your installed app version and the [upstream release](https://github.com/bitxeno/atvloadly/releases) matching its image tag. See [corresponding source and third-party notices](https://github.com/robinerhardt/ha-atvloadly-app/blob/main/atvloadly/THIRD_PARTY_NOTICES.md) for details.
