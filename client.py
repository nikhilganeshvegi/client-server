
import socket
import json
session_id = None
def send_request(method, path, body=None):

    global session_id
    socket_obj = socket.socket()
    socket_obj.connect(('127.0.0.1', 5000))
    if body:
        body_true = json.dumps(body).encode('utf-8')
    else:
        body_true = b""
    header = (
        f'{method} {path} HTTP/1.1\r\n'
        f'Host: localhost\r\n'
        f'Content-Type: application/json\r\n'
        f'Content-Length: {len(body_true)}\r\n'
    )
    if session_id:
        header += f'Cookie: session_id={session_id}\r\n'

    header += '\r\n'
    socket_obj.sendall(header.encode() + body_true)
    response = b''
    while True:
        data = socket_obj.recv(4096)

        if not data:
            break

        response += data

    socket_obj.close()

    response = response.decode()

    response_headers = response.split('\r\n\r\n', 1)[0]

    for line in response_headers.split('\r\n'):
        if line.lower().startswith('set-cookie:'):
            session_id = line.split('=', 1)[1].strip()

    return response

regester_body = {
    
}
response = send_request('GET','/profile')

print(response)
