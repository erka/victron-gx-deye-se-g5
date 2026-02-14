# victron-gx-deye-se-g5

D-Bus inverter service for [Victron Energy Venus OS](https://github.com/victronenergy/venus) to support **Deye SE-G5** inverters.

This service inverts battery current and power values on the D-Bus to correctly integrate with Deye inverters that report values with opposite sign conventions.

---

## Highlights

- **Automatic value inversion**: negates battery current and power every second.
- **D-Bus integration**: listens and modifies values on the system D-Bus.
- **Simple and lightweight**: single Python 3 script, minimal dependencies.
- **Daemontools supervision**: runs as a supervised service with automatic restart.
- **Python 3 only**.

---

## Requirements

- Venus OS / GX device with root access.
- `python3` available on the target.
- Battery service available on D-Bus (e.g., `com.victronenergy.battery.socketcan_can0`).

---

## Installation

On your Venus OS / GX device (via SSH as root):

```sh
wget https://github.com/erka/victron-gx-deye-se-g5/archive/refs/heads/main.zip
unzip main.zip && mv victron-gx-deye-se-g5-main /data/victron-gx-deye-se-g5 && rm main.zip
cd /data/victron-gx-deye-se-g5/
chmod a+x install.sh
./install.sh
```

What `install.sh` does:

- Writes/updates `service/run` with an **absolute path** and `python3` exec.
- Links `/service/<folder-name>` → `service/` so daemontools supervises it.
- Ensures persistence by appending `install.sh` to `/data/rc.local`.

To restart the service: `/data/victron-gx-deye-se-g5/restart.sh`

To remove the service (code remains on disk): `/data/victron-gx-deye-se-g5/uninstall.sh`

## Credits

<https://community.victronenergy.com/t/multiplus-ii-gx-deye-se-g5-1pro/38316/10>
