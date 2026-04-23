import socket  # importing socket module

HOST = "127.0.0.1"
PORT = 12345

# Create socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect((HOST, PORT))
print("Connected to server...")

while True:
    message = input("Enter number to check prime (or 'exit'): ")

    if message.lower() == "exit":
        break

    # Send data
    client_socket.send(message.encode())

    # Receive response
    response = client_socket.recv(1024).decode()

    print(f"Server: {response}")

client_socket.close()
print("Connection closed.")
