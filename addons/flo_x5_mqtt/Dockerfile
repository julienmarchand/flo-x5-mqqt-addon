# Build glavoie/flo-x5-mqtt from a reviewed upstream commit on a current,
# patched base image, instead of trusting the unpinned :latest image.
FROM python:3.11-alpine

# Upstream commit reviewed on 2026-12-20 (latest upstream change: 2023-12-30).
# Bump only after reviewing the upstream diff.
ARG FLO_COMMIT=e7c60a1317325b47053eef38b08e46212e423ca3

WORKDIR /app
RUN apk add --no-cache git \
 && git clone https://github.com/glavoie/flo-x5-mqtt /tmp/src \
 && git -C /tmp/src checkout "$FLO_COMMIT" \
 && cp -r /tmp/src/main.py /tmp/src/flo_client /app/ \
 && rm -rf /tmp/src \
 && apk del git \
 && pip install --no-cache-dir \
      "requests>=2.32.4" \
      "ha_mqtt_discoverable==0.13.0" \
      "pkce==1.0.3"

# Local patch over upstream flo_client/device.py: adds Power (W) and a
# lifetime Total Energy (kWh) sensor for the Energy dashboard, and keeps
# energy updated after a session stops. Re-check it when bumping FLO_COMMIT.
COPY device.py /app/flo_client/device.py
COPY run.py /run.py

# ENTRYPOINT, not CMD: the previous base image set an ENTRYPOINT that
# silently swallowed our CMD, so run.py never ran.
ENTRYPOINT ["python3", "-u", "/run.py"]
