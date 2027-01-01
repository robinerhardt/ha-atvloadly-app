ARG BUILD_FROM="bitxeno/atvloadly:v0.10.1@sha256:0eaa1b697b1055afd0159e4072962f86fefc3cd2cf48811c7553ff321621aa50"
FROM ${BUILD_FROM}

ARG BUILD_FROM
ARG BUILD_VERSION
ARG BUILD_ARCH

LABEL \
    io.hass.version="${BUILD_VERSION}" \
    io.hass.type="app" \
    io.hass.arch="${BUILD_ARCH}" \
    org.opencontainers.image.title="atvloadly Home Assistant App" \
    org.opencontainers.image.source="https://github.com/robinerhardt/ha-atvloadly-app" \
    org.opencontainers.image.licenses="AGPL-3.0-only"

ENV SERVICE_PORT="5533" \
    DBUS_SYSTEM_BUS_ADDRESS="unix:path=/run/dbus/system_bus_socket" \
    PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

# atvloadly's Linux discovery implementation talks to Avahi through D-Bus.
# Keep both services inside the container instead of exposing the host D-Bus.
RUN chmod 1777 /tmp \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get -o Acquire::Retries=3 -o APT::Update::Error-Mode=any update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        avahi-daemon \
        dbus python3 python3-yaml \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Ship the license and source information with the locally built image.
COPY LICENSE THIRD_PARTY_NOTICES.md /usr/share/doc/ha-atvloadly-app/
RUN upstream_ref="${BUILD_FROM#bitxeno/atvloadly:}" \
    && upstream_ref="${upstream_ref%@*}" \
    && wrapper_source="https://github.com/robinerhardt/ha-atvloadly-app" \
    && if [ -n "${BUILD_VERSION}" ]; then wrapper_source="${wrapper_source}/tree/v${BUILD_VERSION}"; fi \
    && printf '%s\n' \
        "Home Assistant wrapper source: ${wrapper_source}" \
        "Upstream image: ${BUILD_FROM}" \
        "Upstream source: https://github.com/bitxeno/atvloadly/tree/${upstream_ref}" \
        "See LICENSE and THIRD_PARTY_NOTICES.md in this directory." \
        > /usr/share/doc/ha-atvloadly-app/SOURCE.txt

COPY avahi-daemon.conf /etc/avahi/avahi-daemon.conf
COPY disable-web-terminal.sh /usr/local/sbin/bash
COPY run.sh /run-app.sh
COPY configure.py /configure.py

# Keep the upstream entrypoint's data/bootstrap steps; only switch its config
# input to the generated runtime copy. Fail the build if upstream changes it.
RUN chmod 0755 /usr/local/sbin/bash /run-app.sh \
    && grep -Fq -- '-c /data/config.yaml' /entrypoint.sh \
    && sed -i 's@-c /data/config.yaml@-c /run/atvloadly/config.yaml@' /entrypoint.sh \
    && sed -i '2i# Modified by the Home Assistant wrapper (documented 2026-12-17): runtime configuration path.' /entrypoint.sh

EXPOSE 5533/tcp

# Check that the local TCP listener is alive. Upstream /healthcheck may return
# 503 when a signed app expires; that condition should not restart the wrapper.
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["python3", "/configure.py", "--healthcheck"]

ENTRYPOINT ["/run-app.sh"]
