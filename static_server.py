import os
from datetime import datetime

from utils import WEB_ROOT, DEFAULT_FILE
from http__ import HttpResponse

class MimeTypes:
    def __init__(self):

        self.types = {

            ".html": "text/html",
            ".htm": "text/html",
            ".css": "text/css",
            ".js": "application/javascript",
            ".json": "application/json",
            ".txt": "text/plain",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".gif": "image/gif",
            ".svg": "image/svg+xml",
            ".ico": "image/x-icon",
            ".pdf": "application/pdf",
            ".zip": "application/zip",
            ".mp3": "audio/mpeg",
            ".mp4": "video/mp4",
        }




    def get_type(self, filename):

        extension = os.path.splitext(filename)[1].lower()

        #unknown type => binary
        return self.types.get(extension, "application/octet-stream")
    
    
    
class FileHandler:

    def __init__(self):

        self.mime = MimeTypes()
        
        

    def get_response(self, request_path):

        if request_path == "/":
            request_path = "/" + DEFAULT_FILE

        request_path = os.path.normpath(request_path)

        #prevent directory traversal
        if ".." in request_path:
            return self._error_response(403, "403 Forbidden")

        file_path = os.path.join(
            WEB_ROOT,
            request_path.lstrip("/")
        )

        if not os.path.isfile(file_path):
            return self._error_response(404, "404 Not Found")

        with open(file_path, "rb") as file:
            content = file.read()

        response = HttpResponse()
        response.set_status(200)
        response.set_header(
            "Content-Type",
            self.mime.get_type(file_path)
        )

        response.set_body(content)

        return response
    
    

    def _error_response(self, status_code, message):

        response = HttpResponse()
        response.set_status(status_code)
        response.set_header(
            "Content-Type",
            "text/plain"
        )

        response.set_body(message)

        return response



class Router:

    def __init__(self):

        self.file_handler = FileHandler()
        
        
        

    def route(self, request):

        if request.method != "GET":
            return self.method_not_allowed()

        if request.path == "/hello":
            return self.hello()

        #returns current server time
        if request.path == "/time":
            return self.current_time()

        #treat it like a static file for anythinge else
        return self.file_handler.get_response(request.path)
    
    
    

    def hello(self):

        response = HttpResponse()
        response.set_status(200)
        response.set_header("Content-Type", "text/plain")
        response.set_body("Hello from MiniHTTPServer!")

        return response
    
    
    
    

    def current_time(self):

        response = HttpResponse()

        response.set_status(200)
        response.set_header("Content-Type", "text/plain")

        #might be useful later
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        response.set_body(current_time)

        return response
    
    
    
    

    def method_not_allowed(self):

        response = HttpResponse()

        response.set_status(405)
        response.set_header("Content-Type", "text/plain")

        response.set_body("405 Method Not Allowed")

        return response