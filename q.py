import ipaddress
import platform
import subprocess
import socket
import csv
import time
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

NETWORK = "192.168.1.0/24"
TIMEOUT_MS = "800"
MAX_WORKERS = 64
LOG_FILE = "online_devices_log.csv"
SCAN_INTERVAL_SECONDS = 300

def ping_host(ip):
    system = platform.system().lower()
    if system == "windows":
        cmd = ["ping", "-n", "1", "-w", TIMEOUT_MS, str(ip)]
    else:
        cmd = ["ping", "-c", "1", "-W", "1", str(ip)]

    result = subprocess.run(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return result.returncode == 0

def resolve_name(ip):
    try:
        return socket.gethostbyaddr(str(ip))[0]
    except Exception:
        return ""

def scan_network(network_cidr):
    net = ipaddress.ip_network(network_cidr, strict=False)
    online = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_map = {executor.submit(ping_host, ip): ip for ip in net.hosts()}
        for future in as_completed(future_map):
            ip = future_map[future]
            try:
                if future.result():
                    hostname = resolve_name(ip)
                    online.append((str(ip), hostname))
            except Exception:
                pass

    online.sort(key=lambda x: tuple(int(part) for part in x[0].split(".")))
    return online

def append_log(devices):
    timestamp = datetime.now().isoformat(timespec="seconds")
    file_exists = False
    try:
        with open(LOG_FILE, "r", encoding="utf-8"):
            file_exists = True
    except FileNotFoundError:
        file_exists = False

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "ip", "hostname"])
        for ip, hostname in devices:
            writer.writerow([timestamp, ip, hostname])

def print_devices(devices):
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Online devices:")
    if not devices:
        print("No devices responded.")
        return
    for ip, hostname in devices:
        print(f"- {ip}" + (f" ({hostname})" if hostname else ""))

def main():
    print(f"Starting scan loop for network {NETWORK}")
    print(f"Logging to: {LOG_FILE}")
    while True:
        devices = scan_network(NETWORK)
        print_devices(devices)
        append_log(devices)
        print(f"Sleeping for {SCAN_INTERVAL_SECONDS} seconds...")
        time.sleep(SCAN_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
