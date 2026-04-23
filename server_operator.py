import socket  # importing socket module

# Define server address and port
HOST = "127.0.0.1"
PORT = 12345

# Create a TCP/IP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket
server_socket.bind((HOST, PORT))

# Start listening (only once)
server_socket.listen(5)

print("Server is Running...")

# Keep server running continuously
while True:
    # Accept connection from client
    client_socket, addr = server_socket.accept()
    print(f"Connected by {addr}")

    # Receive data continuously
    while True:
        data = client_socket.recv(1024).decode()

        # Check if client disconnected
        if not data:
            break

        try:
            # Split input (e.g., "10 + 5")
            operand1, operator, operand2 = data.split()

            operand1 = float(operand1)
            operand2 = float(operand2)

            # Perform operation
            if operator == '+':
                result = operand1 + operand2
            elif operator == '-':
                result = operand1 - operand2
            elif operator == '*':
                result = operand1 * operand2
            elif operator == '/':
                if operand2 == 0:
                    result = "Error: division by zero"
                else:
                    result = operand1 / operand2
            else:
                result = "Error: invalid operator"

        except Exception as e:
            result = f"Error: {str(e)}"

        # Send result back to client
        client_socket.send(str(result).encode())
        print(result)
    # Close client connection
    client_socket.close()
