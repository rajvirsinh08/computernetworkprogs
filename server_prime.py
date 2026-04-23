import socket  # importing socket module

HOST = "127.0.0.1"
PORT = 12345

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind and listen
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print("Server is Running...")

while True:
    client_socket, addr = server_socket.accept()
    print(f"Connected by {addr}")

    while True:
        data = client_socket.recv(1024).decode()

        # If client disconnects
        if not data:
            break

        try:
            n = int(data)

            # Prime logic
            if n <= 1:
                result = "Not a Prime Number"
            else:
                for i in range(2, n):
                    if n % i == 0:
                        result = "Not a Prime Number"
                        break
                else:
                    result = "Prime Number"

        except:
            result = "Invalid Input"

        # Send result to client
        client_socket.send(result.encode())
        print(f"Processed {n} → {result}")

    client_socket.close()
