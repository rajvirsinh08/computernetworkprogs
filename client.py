import socket #importing socket module for networking

#Define server addresss and port
HOST = "127.0.0.1"
PORT = 12345

#create a tcp/ip socket
client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#connect to teh server using the specified host and port

client_socket.connect((HOST,PORT))

#continously send messages to the server
while True:
    #take input from the server
    message = input("Enter text which convert it to Upper case (or 'exit' for exit)")

    #if user types exit 
    if  message.lower() == "exit":
        break
    # send the message to teh server
    client_socket.send(message.encode())

    #recieve  the response from the server(max 1024 bytes) and decode it
    response=client_socket.recv(1024).decode()

    #print teh message
    print(f"server: {response}")

#close the connection after loop
client_socket.close()
