"""Home Assistant add-on entrypoint for glavoie/flo-x5-mqtt.

Reads the add-on options HA Supervisor writes to /data/options.json,
exposes them as the environment variables the daemon expects, and
persists the daemon's state folder under /data.
"""
import json
import os
import shutil
import sys

with open("/data/options.json") as f:
    opts = json.load(f)

# Fail early with a clear message instead of an opaque API error.
required = ["flo_username", "flo_password", "flo_station_name",
            "hass_mqtt_host", "hass_mqtt_port"]
missing = [k for k in required if opts.get(k) in (None, "")]
if missing:
    print("Missing required add-on options: " + ", ".join(missing), flush=True)
    sys.exit(1)

env = os.environ.copy()
env.update({
    "FLO_USERNAME": opts["flo_username"],
    "FLO_PASSWORD": opts["flo_password"],
    "FLO_STATION_NAME": opts["flo_station_name"],
    "HASS_MQTT_HOST": opts["hass_mqtt_host"],
    "HASS_MQTT_PORT": str(opts["hass_mqtt_port"]),
    "HASS_MQTT_USERNAME": opts.get("hass_mqtt_username", ""),
    "HASS_MQTT_PASSWORD": opts.get("hass_mqtt_password", ""),
    "FLO_LOG_LEVEL": opts.get("log_level", "INFO"),
})

# The daemon needs ./data next to main.py; keep it in /data so it survives rebuilds.
os.makedirs("/data/flo_data", exist_ok=True)
if os.path.isdir("/app/data") and not os.path.islink("/app/data"):
    shutil.rmtree("/app/data")
if not os.path.lexists("/app/data"):
    os.symlink("/data/flo_data", "/app/data")

os.chdir("/app")
os.execvpe("python3", ["python3", "/app/main.py"], env)
