import socket
import json
socket_obj = socket.socket()
socket_obj.connect(('127.0.0.1',5000))
body = {
        "password":"Ganesh@4321",
        "email":"nikhilganeshvegi@gmail.com"
        }
body_true = json.dumps(body).encode("utf-8")
content_length = len(body_true)
header = f"POST /login http/1.1\r\ncontent-type:application/json\r\ncontent-length:{content_length}\r\n\r\n".encode("utf-8")
socket_obj.send(header+body_true)
data = socket_obj.recv(1024)
print(data.decode())

