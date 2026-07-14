import socket
import time

from utils import (
    HOST,
    PORT,
    SOCKET_BUFFER_SIZE,
    MAX_WORKERS,
    ServerLogger,
)

from http__ import HttpParser
from static_server import Router
from worker import WorkerPool


class HttpServer:

    def __init__(self):

        self.host = HOST
        self.port = PORT

        self.parser = HttpParser()
        self.router = Router()
        self.logger = ServerLogger()
        self.worker_pool = WorkerPool(MAX_WORKERS)

        self.server_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        #lets us restart the server without waiting
        self.server_socket.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

    def start(self):

        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen()

        self.logger.log_info(
            f"server running at http://{self.host}:{self.port}"
        )

        try:

            while True:

                client_socket, client_addr = self.server_socket.accept()

                self.logger.log_info(
                    f"connection from {client_addr[0]}:{client_addr[1]}"
                )

                self.worker_pool.submit(
                    self.handle_client,
                    client_socket,
                    client_addr
                )

        except KeyboardInterrupt:

            self.logger.log_info("stopping server")

        finally:

            self.server_socket.close()

    def handle_client(self, client_socket, client_addr):

        try:

            request_data = client_socket.recv(SOCKET_BUFFER_SIZE)

            if not request_data:
                return

            request = self.parser.parse(request_data)

            if request is None:
                return

            self.logger.log_info(
                f"{request.method} {request.path}"
            )

            response = self.router.route(request)

            #time.sleep(3) #for test.py
            client_socket.sendall(response.build())

            self.logger.log_request(
                client_addr[0],
                request.method,
                request.path,
                response.status_code
            )

        except Exception as error:

            self.logger.log_error(str(error))

        finally:

            client_socket.close()


if __name__ == "__main__":

    server = HttpServer()
    server.start()