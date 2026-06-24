import logging
import sys
from threading import Lock
from concurrent.futures import ThreadPoolExecutor as TPE
from client import Client
from readSensor import Sensor

class TeleData:
    def __init__(self):
        # Config
        self.is_data_on_display = False
        self.request_data = True

        # Battery
        self.battery_percentage = None
        self.battery_temperature = None
        self.charging_status = None

        # CPU
        self.cpu_usage = None
        self.cpu_load_avg = None

        # Memory
        self.ram_used = None
        self.ram_free = None
        self.ram_total = None

        # Storage
        self.storage_used = None
        self.storage_free = None
        self.storage_total = None

        # Uptime
        self.uptime = None

        # GPS / Location
        self.latitude = None
        self.longitude = None
        self.altitude = None
        self.speed = None
        self.bearing = None
        self.gps_accuracy = None

        # Wi-Fi
        self.wifi_ssid = None
        self.wifi_signal_strength = None

        # Cellular
        self.mobile_network_type = None
        self.mobile_operator = None
        self.cell_info = None

        # Internet
        self.public_ip = None
        self.download_speed = None
        self.upload_speed = None


if __name__ == "__main__":
    format = "%(asctime)s: %(message)s"
    logging.basicConfig(format=format, level=logging.INFO, datefmt="%H:%M:%S")

    if len(sys.argv) != 3:
        print("Usage: python start-client.py <host> <port>")
        sys.exit(1)

    HOST = sys.argv[1]
    PORT = sys.argv[2]

    sensor_lock = Lock()
    teleData = TeleData()

    sensor = Sensor(teleData, sensor_lock)
    client = Client(HOST, PORT, sensor_lock, teleData)

    with TPE(max_workers=2) as executor:
        executor.submit(sensor.write_sensor_data, )
        executor.submit(client.execute, )