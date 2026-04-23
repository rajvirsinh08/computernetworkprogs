import socket

HOST = "127.0.0.1"
PORT = 12345

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect((HOST, PORT))

while True:
    message = input("Enter number for factorial (or 'exit'): ")

    if message.lower() == "exit":
        break

    client_socket.send(message.encode())

    result = client_socket.recv(1024).decode()
    print("Server:", result)

client_socket.close()
