ARG BUILD_FROM="bitxeno/atvloadly:v0.8.8@sha256:25e12df09fff9b60153dea4e040b8870a246000a403e3ec24c3c66f76d9ef857"
FROM ${BUILD_FROM}

ARG BUILD_VERSION
ARG BUILD_ARCH

LABEL \
    io.hass.version="${BUILD_VERSION}" \
    io.hass.type="app" \
    io.hass.arch="${BUILD_ARCH}" \
    org.opencontainers.image.title="atvloadly Home Assistant App" \
    org.opencontainers.image.source="https://github.com/robinerhardt/ha-atvloadly-app"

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

COPY avahi-daemon.conf /etc/avahi/avahi-daemon.conf
COPY disable-web-terminal.sh /usr/local/sbin/bash
COPY run.sh /run-app.sh
COPY configure.py /configure.py

# Keep the upstream entrypoint's data/bootstrap steps; only switch its config
# input to the generated runtime copy. Fail the build if upstream changes it.
RUN chmod 0755 /usr/local/sbin/bash /run-app.sh \
    && grep -Fq -- '-c /data/config.yaml' /entrypoint.sh \
    && sed -i 's@-c /data/config.yaml@-c /run/atvloadly/config.yaml@' /entrypoint.sh

EXPOSE 5533/tcp

# Check that the local TCP listener is alive. Upstream /healthcheck may return
# 503 when a signed app expires; that condition should not restart the wrapper.
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["python3", "/configure.py", "--healthcheck"]

ENTRYPOINT ["/run-app.sh"]
