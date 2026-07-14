import os
import threading
from datetime import datetime


HOST = "127.0.0.1"
PORT = 8080

SOCKET_BUFFER_SIZE = 4096

#static files are served main repo only
WEB_ROOT = "static"

DEFAULT_FILE = "index.html"
SERVER_SIGNATURE = "MiniHTTPServer/1.0"
SUPPORTED_METHODS = ("GET",)
LOG_FILE = "logs/server.log"
MAX_WORKERS = 4 #increase this for more concurrent clients


class ServerLogger:
    def __init__(self):

        self._lock = threading.Lock()

        log_directory = os.path.dirname(LOG_FILE)

        #create logs folder if it doesnt exist
        if log_directory:
            os.makedirs(log_directory, exist_ok=True)



    def _timestamp(self):

        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")



    def log_info(self, text):

        with self._lock:
            print(f"[INFO] [{self._timestamp()}] {text}")



    def log_error(self, text):

        with self._lock:
            print(f"[ERROR] [{self._timestamp()}] {text}")



    def log_request(self, ip, method, path, status):

        log_entry = (
            f"[{self._timestamp()}] "
            f"{ip} {method} {path} {status}"
        )

        with self._lock:

            print(log_entry)

            with open(LOG_FILE, "a") as logfile: #keep a copy in the log file
                logfile.write(log_entry + "\n")