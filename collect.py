#!/usr/bin/env python3

import json
import re
import subprocess
from pathlib import Path


TOKEN_FILE = Path.home() / ".config/hal-dashboard/coolercontrol-token"
METRICS_URL = "http://127.0.0.1:11987/metrics"


def get_metrics() -> str:
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()

    result = subprocess.run(
        [
            "curl",
            "-s",
            "-H",
            f"Authorization: Bearer {token}",
            METRICS_URL,
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    return result.stdout


def extract_value(metrics: str, pattern: str) -> float | None:
    match = re.search(pattern, metrics, re.MULTILINE)
    return float(match.group(1)) if match else None


def get_memory() -> dict[str, float]:
    values: dict[str, int] = {}

    with open("/proc/meminfo", encoding="utf-8") as handle:
        for line in handle:
            key, raw = line.split(":", 1)
            values[key] = int(raw.strip().split()[0])

    total_gb = values["MemTotal"] / 1024 / 1024
    available_gb = values["MemAvailable"] / 1024 / 1024
    used_gb = total_gb - available_gb

    return {
        "used_gb": round(used_gb, 1),
        "total_gb": round(total_gb, 1),
        "percent": round((used_gb / total_gb) * 100, 1),
    }


def main() -> None:
    metrics = get_metrics()

    ram_temps = re.findall(
        r'coolercontrol_temperature_celsius\{device="spd5118".*?\}\s+([0-9.]+)',
        metrics,
    )

    data = {
        "cpu": {
            "temp_c": extract_value(
                metrics,
                r'coolercontrol_temperature_celsius\{.*?device_type="CPU".*?\}\s+([0-9.]+)',
            ),
            "load_percent": extract_value(
                metrics,
                r'coolercontrol_duty_percent\{.*?device_type="CPU".*?channel="CPU Load".*?\}\s+([0-9.]+)',
            ),
        },
        "gpu": {
            "temp_c": extract_value(
                metrics,
                r'coolercontrol_temperature_celsius\{device="amdgpu".*?\}\s+([0-9.]+)',
            ),
            "load_percent": extract_value(
                metrics,
                r'coolercontrol_duty_percent\{device="amdgpu".*?channel="GPU Load"\}\s+([0-9.]+)',
            ),
            "power_w": extract_value(
                metrics,
                r'coolercontrol_power_watts\{device="amdgpu".*?\}\s+([0-9.]+)',
            ),
        },
        "memory": get_memory(),
        "ram_temps_c": [float(value) for value in ram_temps],
    }

    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
