import socket

HOST = "127.0.0.1"
PORT = 12345

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

while True:
    num = input("Enter number (or 'exit':")
    
    if num.lower() == 'exit':
        break
    
    client_socket.send(num.encode())
    
    result = client_socket.recv(1024).decode()
    print("Fibonacci Series:", result)

client_socket.close()
