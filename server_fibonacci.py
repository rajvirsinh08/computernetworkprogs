import socket

HOST = "127.0.0.1"
PORT = 12345

# create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print("Server is running...")

# function to generate fibonacci series
def fibonacci(n):
    if n < 0:
        return "Error: Negative number"
    elif n == 0:
        return []
    elif n == 1:
        return [0]
    
    series = [0, 1]
    for i in range(2, n):
        series.append(series[-1] + series[-2])
        
    return series

while True:
    client_socket, addr = server_socket.accept()
    print(f"Connected by {addr}")
    
    while True:
        data = client_socket.recv(1024).decode()
        
        if not data:
            break
        
        try:
            num = int(data)
            result = fibonacci(num)
            
        except:
            result = "Error: Invalid input"
        
        client_socket.send(str(result).encode())

        print(f"Fibonacci series: {result}") 
    
    client_socket.close()
