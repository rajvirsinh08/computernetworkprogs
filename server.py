import socket #importing socket module for networking

#Define server addresss and port
HOST = "127.0.0.1"
PORT = 12345

#create a tcp/ip socket
server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#connect to teh server using the specified host and port
server_socket.bind((HOST,PORT))

print("Server is Running...")

#keep teh server running continously 
while True:
    #Allow upto 5 queued client machines
    server_socket.listen(5)

    #Accept connection from a client
    client_socket,addr = server_socket.accept()
    print(f"connected by {addr}")#display client address
    
    # Continously receive data 
    while True:
        data = client_socket.recv(1024).decode()

        #if data not  there break the loop
        if not data:
            break

        print(f"Recieved: {data}")

        #Convert the recievec message to upper case
        response = data.upper()

        #send themodified respoinse back to the client
        client_socket.send(response.encode())

#close the connection after loop
client_socket.close()
