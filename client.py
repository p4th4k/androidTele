import selectors
import socket
import traceback
import logging
from lib import teleClient

sel = selectors.DefaultSelector()

class Client:
    def __init__(self, host, port, sensor_lock, teleData):
        self.host = host
        self.port = port
        self.sensor_lock = sensor_lock
        self.teleData = teleData

    def _start_connection(self):
        addr = (self.host, self.port)
        logging.info(f"Starting connection to {addr}")
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setblocking(False)
        sock.connect_ex(addr)
        events = selectors.EVENT_READ | selectors.EVENT_WRITE
        tele_client = teleClient.Message(sel, sock, addr, self.teleData ,self.sensor_lock)
        sel.register(sock, events, data=tele_client)

    def execute(self):
        self._start_connection()
        try:
            while True:
                events = sel.select(timeout=1)
                for key,mask in events:
                    message = key.data
                    try:
                        message.process_events(mask)
                    except Exception:
                        print(
                            f"Main: Error: Exception for {message.addr}:\n"
                            f"{traceback.format_exc()}"
                        )
                        message.close()
                if not sel.get_map():
                    continue
        except KeyboardInterrupt:
            logging.info("Shutting down.")
        finally:
            sel.close()

if __name__ == "__main__":
    format = "%(asctime)s: %(message)s"
    logging.basicConfig(format=format, level=logging.INFO, datefmt="%H:%M:%S")
    client = Client("127.0.0.1", 8080)
    client.execute()

'''
Workflow:
Prepare the request data that we want to send
    |
Start the connection with host, attach the message class and register the event
    |
run an infinite loop:
1. Check if there is any event: process it
2. If no event currently present, either maintain connection or kill it
    |
Catch keyboard interrupt and finally close the register
'''