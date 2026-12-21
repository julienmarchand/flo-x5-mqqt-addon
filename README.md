# homeassistant

Home Assistant setup files.

## Add-ons

### `addons/flo_x5_mqtt`: Flo X5 MQTT

Runs [glavoie/flo-x5-mqtt](https://github.com/glavoie/flo-x5-mqtt) as a local add-on on
Home Assistant OS. The daemon syncs a flo X5 EV charger (flo.ca API) to Home Assistant over
MQTT discovery. This only packages the upstream Docker image (`glavoie84/flo-x5-mqtt`);
all credit for the daemon goes to its author.

#### Install (local add-on)

1. Install the **Mosquitto broker** add-on and create an MQTT user.
2. Install **Advanced SSH & Web Terminal** (or Samba) to reach the `/addons` share.
3. Copy `addons/flo_x5_mqtt/` to `/addons/flo_x5_mqtt/` on the HA host.
4. Settings, Add-ons, Add-on Store, menu, **Check for updates**. It appears under **Local add-ons**.
5. Install it, open the **Configuration** tab, fill in your flo.ca and MQTT details, **Save**, then **Start**.

After editing any file under `/addons/flo_x5_mqtt/`, use **Rebuild**, not Restart.

#### Options

| Option | Description |
| --- | --- |
| `flo_username` / `flo_password` | flo.ca account credentials |
| `flo_station_name` | Station name, e.g. `AAE-00123` |
| `hass_mqtt_host` / `hass_mqtt_port` | `core-mosquitto` / `1883` for the Mosquitto add-on |
| `hass_mqtt_username` / `hass_mqtt_password` | MQTT user created for this add-on |
| `log_level` | `DEBUG`, `INFO`, `WARNING`, `ERROR` |

Credentials belong in the add-on's Configuration tab only. Never commit them.

#### Install from the add-on store

If this repo is public, add `https://github.com/julienmarchand/homeassistant` under
Add-on Store, menu, Repositories, and install without copying files by hand. The repo is
currently private, so use the local-add-on steps above.

#### Security notes

- The image is built from upstream source at a pinned, reviewed commit (`FLO_COMMIT` in the
  `Dockerfile`) on a current `python:3.11-alpine` base, not from the unpinned
  `glavoie84/flo-x5-mqtt:latest` image. To update, review the upstream diff, bump
  `FLO_COMMIT` and the add-on `version`, then **Rebuild**. Rebuilding also picks up base-image
  security patches.
- The daemon keeps a flo.ca refresh token (full account access) in the add-on's data folder.
  `run.py` restricts it to owner-only permissions, but it and your password are included in
  HA backups, so keep backup encryption on.
- Never put credentials in files in this repo or in `/addons/`. Use the Configuration tab.
