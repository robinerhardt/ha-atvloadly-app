# Licensing and corresponding source

## Home Assistant wrapper

The original wrapper source, scripts, and documentation in
[robinerhardt/ha-atvloadly-app](https://github.com/robinerhardt/ha-atvloadly-app)
are licensed under GNU AGPL-3.0-only. Copyright (c) 2026 Robin Erhardt and
contributors. See [LICENSE](LICENSE). Third-party works retain their own
copyright and license terms.

The app is built locally from the pinned upstream Docker image in
[Dockerfile](Dockerfile). It is not an official atvloadly or Home Assistant app.

## Upstream atvloadly

Copyright belongs to bitxeno and the original contributors. Upstream atvloadly
is distributed under [GNU AGPL v3](https://github.com/bitxeno/atvloadly/blob/master/LICENSE).

To obtain source for an installed release, without charge:

1. Open the [wrapper release list](https://github.com/robinerhardt/ha-atvloadly-app/releases)
   and select the tag matching your installed Home Assistant app version
   (for example, `v0.9.1-2` for app version `0.9.1-2`). Download the
   source archive, which includes the build and installation scripts.
2. In that tag's `atvloadly/Dockerfile`, read the pinned `BUILD_FROM`
   image tag and digest. The upstream tag is the app version without the
   wrapper revision.
3. Download the matching upstream source from the
   [atvloadly release list](https://github.com/bitxeno/atvloadly/releases).
   For the initial version covered by this notice, the source is
   [v0.9.1](https://github.com/bitxeno/atvloadly/tree/v0.9.1), at
   [commit cba1029](https://github.com/bitxeno/atvloadly/commit/cba10297159fa3a7e719695fb48be4f5351dd7b5).
   See the upstream Dockerfile and build instructions in that revision.
4. The installed container also contains `/usr/share/doc/ha-atvloadly-app/SOURCE.txt`
   identifying its upstream image and the source locations for its versions.
   The license and this notice are in the same directory.

The upstream application binary is used as supplied by upstream. The wrapper
changes the upstream entrypoint to pass the generated runtime configuration
instead of the user-editable configuration. It also adds private D-Bus and
Avahi services, resolves Home Assistant options and ports, and prevents the
upstream web terminal from spawning a shell. The modification to the upstream
entrypoint is made in the wrapper Dockerfile and is marked in the resulting
file. These modifications are documented on 2026-12-17.

## Other upstream components and branding

The base image includes separately licensed components. For atvloadly v0.9.1,
the upstream Dockerfile identifies, among others:

- [PlumeImpactor v2.7.1-patch.18](https://github.com/bitxeno/PlumeImpactor/tree/v2.7.1-patch.18),
  [MIT license](https://github.com/bitxeno/PlumeImpactor/blob/v2.7.1-patch.18/LICENSE).
- [usbmuxd2 v0.0.4](https://github.com/bitxeno/usbmuxd2/tree/v0.0.4),
  [LGPL v3 license](https://github.com/bitxeno/usbmuxd2/blob/v0.0.4/LICENSE).
- Ubuntu system packages and additional libraries, with their applicable
  license and copyright notices. Package notices remain in
  `/usr/share/doc/<package>/copyright` where installed.
- Apple-supplied libraries and developer disk images, which may have separate
  proprietary terms. No redistribution rights for these are granted by the
  wrapper's AGPL license.

For later versions consult the exact upstream Dockerfile and component
licenses, not only the examples above. This is a provenance notice, not an
exhaustive license inventory of every dependency in the base image.

The app icon and logo are identical to the original
[atvloadly v0.8.8 logo](https://github.com/bitxeno/atvloadly/blob/v0.8.8/docs/preview/logo.png).
Credit remains with the upstream project. No additional trademark rights are
granted by the wrapper license; the logo is not claimed as original wrapper
artwork.

## Distribution

The repository provides source and a local-build recipe. GitHub Actions
validates locally built images; the wrapper does not publish prebuilt images
as part of its current release workflow.

Before distributing any prebuilt image, verify redistribution permission
for non-free assets and make the complete matching Corresponding Source,
required build/install scripts, licenses and notices available for all
covered components, as applicable (including AGPL sections 4–6). A link to
the latest upstream branch alone is insufficient. Preserve source access for
as long as required by the applicable licenses.

If a modified AGPL-covered network application is deployed for others,
ensure its users are prominently offered the corresponding source of that
version as required by section 13. The Home Assistant app documentation
provides source links; if the upstream web application itself is modified in
future, ensure its interface also provides the required source offer.

No license here grants rights to users' credentials, signing certificates,
IPAs or personal data.
