import threading
import urllib.request


URL = "http://127.0.0.1:8080/hello"


def send_request():
    try:
        urllib.request.urlopen(URL).read()
        print("Done")

    except Exception as error:
        print(error)


threads = []

for _ in range(50):
    thread = threading.Thread(target=send_request)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("All requests completed")