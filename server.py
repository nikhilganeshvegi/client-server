import socket
import json
import mysql.connector
import argon2
import secrets
socket_obj = socket.socket()
socket_obj.bind(('127.0.0.1',5000))
socket_obj.listen()
print('server is listening')


def conn_logic():
    return mysql.connector.connect(host = 'localhost',password = 'Gane$h-MySQL-25!',database = 'python',user = 'root')

def parse_code(raw):
    head , seperator, body = raw.partition('\r\n\r\n')
    head = head.split('\r\n')
    method , path , version = head[0].split()
    header = {}
    for i in head[1:]:
        name , seperator,value = i.partition(':')
        header[name.strip().lower()] = value.strip().lower()
    if body:
        body = json.loads(body)
    else:
        body = b""

    return head , header , body , path , method


def post_code(header,body,ph):
    pass_word = body['password']
    if not header.get('content-type') == "application/json":
         return "400" , "invalid user input / needs request body in json format"
    if len(pass_word) > 0:
        hash_pass = ph.hash(pass_word)
    connection = conn_logic()
    cursor = connection.cursor()
    cursor.execute('insert into user_passwords(hash_pass)values(%s)',(hash_pass,))
    connection.commit()
    return "200" , "password_saved"

def post_login_code(header,body,ph):
    connection = conn_logic()
    cursor = connection.cursor()
    cursor.execute("select hash_pass from user_passwords where id = %s",(1,))
    prev_pass = cursor.fetchone()
    try:
        ph.verify(prev_pass[0],body['password'])
        session_id = secrets.token_hex(32)
        cursor.execute('insert into sessions(session_id,user)values(%s,%s)',(session_id,body["name"]))
        connection.commit()
        return "200 OK","login successfull",str(session_id)
    except Exception as e:
        return "400" , str(e)
def get_profile(header,body,ph=None):
    session_id = header.get('session_id')
    connection = conn_logic()
    cursor = connection.cursor()
    cursor.execute('select session_id from profiles where user_name = %s',('nikhil ganesh',))
    result = cursor.fetchone()
    session_1 = header.get('cookie')
    session_1 = session_1.split('=',1)[-1]
    user_name = header.get('user_name')
    if result[0] == session_1:
        cursor.execute("select * from profiles where user_name = %s",(user_name,))
        final_res = cursor.fetchone()
        cursor.close()
        connection.close()
        return '201 OK',final_res
    else:
        cursor.close()
        connection.close()
        return "400","session id is incorrect"

routes = {('POST','/register'):post_code,
          ('POST','/login'):post_login_code,
          ('GET','/profile'):get_profile}

def all_code():
    while True:
        connection , address = socket_obj.accept()
        request = connection.recv(1024)
        request = request.decode()
        head , header , body , path , method = parse_code(request)
        ph = argon2.PasswordHasher()
        handler = routes.get((method,path))
        result = handler(header,body,ph)
        if len(result) >2:
            status,value,session_id = result
        else:
            session_id = None
            status,value = result
        response = (
            f'HTTP/1.1 {status}\r\n'
            f'Content-Type: application/json\r\n'
        )

        if session_id:
            response += f'Set-Cookie: session_id={session_id}\r\n'

        response += (
            '\r\n'
            f'{{"message":"{value}"}}'
        )

        connection.sendall(response.encode())
        connection.close()
all_code()
...









    

    
    





    