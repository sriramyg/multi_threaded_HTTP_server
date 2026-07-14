class HttpRequest:

    def __init__(self):

        self.method = ""
        self.path = ""
        self.version = ""

        self.headers = {}
        self.body = ""


class HttpParser:

    def parse(self, raw_data):

        #to detect invalid utf8 bytes
        try:
            request_text = raw_data.decode("utf-8")
        except UnicodeDecodeError:
            request_text = raw_data.decode("utf-8", errors="ignore")

        request_lines = request_text.split("\r\n")
        

        if not request_lines:
            return None

        first_line = request_lines[0].split()
        

        if len(first_line) != 3:
            return None

        request = HttpRequest()
        

        request.method = first_line[0]
        request.path = first_line[1]
        request.version = first_line[2]

        line_number = 1
        
        

        while line_number < len(request_lines):

            current_line = request_lines[line_number]

            #empty line means headers are done
            if current_line == "":
                break

            if ":" in current_line:
                header, value = current_line.split(":", 1)
                request.headers[header.strip()] = value.strip()

            line_number += 1
            
            

        if "" in request_lines:
            body_start = request_lines.index("") + 1
            request.body = "\r\n".join(request_lines[body_start:])

        return request


class HttpResponse:
    
    

    STATUS_MESSAGES = {
        200: "OK",
        400: "Bad Request",
        403: "Forbidden",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error"
    }

    def __init__(self):
        self.status_code = 200
        self.headers = {}
        self.body = b""
        
        

    def set_status(self, status_code):
        self.status_code = status_code
        
        

    def set_header(self, key, value):
        self.headers[key] = value
        
        

    def set_body(self, body):

        if isinstance(body, str):
            body = body.encode()

        self.body = body
        
        
        

    def build(self):

        status_message = self.STATUS_MESSAGES.get(
            self.status_code,
            "Unknown"
        )

        response_text = (
            f"HTTP/1.1 {self.status_code} {status_message}\r\n"
        )

        #browser uses this to know when the response ends
        self.headers["Content-Length"] = str(len(self.body))

        for header, value in self.headers.items():
            response_text += f"{header}: {value}\r\n"

        response_text += "\r\n"

        return response_text.encode() + self.body