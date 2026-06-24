import subprocess
import json

class Sensor:
    def __init__(self, teleData, sensor_lock):
        self.sensor_lock = sensor_lock
        self.teleData = teleData

    def cmd(self, command):
        return subprocess.run(command, capture_output=True, text=True).stdout.strip()

    def write_sensor_data(self):
        if self.teleData.requestData:
            # Battery
            battery = json.loads(self.cmd(["termux-battery-status"]))

            self.teleData.battery_percentage = battery.get("percentage")
            self.teleData.battery_temperature = battery.get("temperature")
            self.teleData.charging_status = battery.get("status")

            # Location
            location = json.loads(self.cmd(["termux-location"]))

            self.teleData.latitude = location.get("latitude")
            self.teleData.longitude = location.get("longitude")
            self.teleData.altitude = location.get("altitude")
            self.teleData.speed = location.get("speed")
            self.teleData.bearing = location.get("bearing")
            self.teleData.gps_accuracy = location.get("accuracy")

            # Wifi
            wifi = json.loads(self.cmd(["termux-wifi-connectioninfo"]))

            self.teleData.wifi_ssid = wifi.get("ssid")
            self.teleData.wifi_signal_strength = wifi.get("rssi")

            # Cellular
            device_info = json.loads(self.cmd(["termux-telephony-deviceinfo"]))

            self.teleData.mobile_network_type = device_info.get("network_type")
            self.teleData.mobile_operator = device_info.get("network_operator_name")

            self.teleData.cell_info = self.cmd(["termux-telephony-cellinfo"])

            # Memory
            memory = self.cmd(["free", "-m"]).splitlines()

            if len(memory) > 1:
                mem_fields = memory[1].split()

                self.teleData.ram_total = int(mem_fields[1])
                self.teleData.ram_used = int(mem_fields[2])
                self.teleData.ram_free = int(mem_fields[3])

            # Storage
            storage = self. cmd(["df", "-h", "/storage/emulated/0"]).splitlines()

            if len(storage) > 1:
                storage_fields = storage[1].split()

                self.teleData.storage_total = storage_fields[1]
                self.teleData.storage_used = storage_fields[2]
                self.teleData.storage_free = storage_fields[3]

            # CPU
            self.teleData.cpu_load_avg = self.cmd(["cat", "/proc/loadavg"])

            # Raw top output
            self.teleData.cpu_usage = self.cmd(["top", "-bn1"])

            # Internet
            self.teleData.public_ip = self.cmd(["curl", "-s", "ifconfig.me"])

            # Uptime
            self.teleData.uptime = self.cmd(["uptime", "-p"])

            # Speedtest

            self.teleData.download_speed = self.cmd([
                "curl",
                "-o",
                "/dev/null",
                "https://speed.cloudflare.com/__down?bytes=10000000",
                "-w",
                "%{speed_download}",
                "-s"
            ])

            self.teleData.upload_speed = self.cmd([
                "sh",
                "-c",
                "dd if=/dev/zero bs=1M count=5 2>/dev/null | curl -T - https://httpbin.org/put -o /dev/null -s -w '%{speed_upload}'"
            ])

    def print_all(self):
        print(vars(self.teleData))