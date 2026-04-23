import socket

HOST = "127.0.0.1"
PORT = 12345

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))
server_socket.listen(5)   # ✅ must be added

print("Server is Running...")

while True:
    client_socket, addr = server_socket.accept()
    print(f"Connected by {addr}")

    while True:
        data = client_socket.recv(1024).decode()

        if not data:
            break

        try:
            num = int(data)

            if num < 0:
                result = "Error: Factorial not defined for negative numbers"
            else:
                fact = 1
                for i in range(1, num + 1):
                    fact *= i
                result = f"Factorial of {num} is {fact}"

        except:
            result = "Error: Please send a valid integer"

        client_socket.send(result.encode())
        print("Sent:", result)

    client_socket.close()
