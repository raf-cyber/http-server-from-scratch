import socket
from datetime import datetime

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(('localhost', 8080))

server_socket.listen(5)

def log_request(address, method, path, statusCode):
    with open('log_file.txt', 'a', encoding='utf-8') as file:
        DateTime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        file.write(f'{DateTime} {address} {method} {path} {statusCode}\n')


print("Server listening on port 8080....")
while True:
    connection, address = server_socket.accept()

    print(f"Connection recevied form {address}")

    request = connection.recv(1024)
    print(request.decode('utf-8'))

    first_line = request.decode('utf-8').split('\n')[0]
    path = first_line.split()[1]
    method = first_line.split()[0]

    if path == '/':
        file_path = 'www/index.html'
    else:
        file_path = f'www{path}.html'

    if method == 'GET':
        try:
            with open(file_path, 'r') as f:
                response_body = f.read()
            status_code = '200 OK'
        except FileNotFoundError:
            response_body = "<html><body><h1>404 Not Found Error </h1></body></html>"
            status_code = '404 Not Found'

        response = (
            f"HTTP/1.1 {status_code}\r\n"
            "Content-Type: text/html\r\n"
            f"Content-Length: {len(response_body)}\r\n"
            "\r\n"
            f"{response_body}"
        )

        log_request(address, method, path, status_code)

        connection.sendall(response.encode('utf-8'))
        connection.close()

    elif method == 'POST' and path == '/login':
        request_text = request.decode('utf-8')
        headers, body = request_text.split('\r\n\r\n', 1)

        username = body.split('&')[0].split('=')[1]
        password = body.split('&')[1].split('=')[1]

        if username == 'admin' and password == 'password123':
            response_body = "<html><body><h2>Welcome</h2></body></html>"
            status_code = "200 OK"
        else:
            response_body = "<html><body><h2>Invalid credentials!</h2></body></html>"
            status_code = "401 Not Authorized"

        response = (
            f"HTTP/1.1 {status_code}\r\n"
            "Content-Type: text/html\r\n"
            f"Content-Length: {len(response_body)}\r\n"
            "\r\n"
            f"{response_body}"
        )

        log_request(address, method, path, status_code)
        connection.sendall(response.encode('utf-8'))
        connection.close()