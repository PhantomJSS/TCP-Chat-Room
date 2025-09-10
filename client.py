## The following program is the client side of a TCP Chat Room that allows a client to send and receive messages

## Import the necessary libraries
import threading
import socket

## Requests the user for an alias before creating a socket with IPv4 addressing and TCP connection to attempt to connect to the server
alias = input("Please choose an alias for your chat session: ")
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 60000))

## Client receieve method that handles the client receivng messages from the server
def clientreceive():
    while True:
        ## Decodes the incoming message from bytes to string (Sockets send and receieve raw bytes so conversion is needed)
        try:
            msg = client.recv(1024).decode('utf-8')

            ## If the server is looking for an alias, the client's alias is sent over, otherwise the message is simply printed that was received from the server
            if msg == "Alias?":
                client.send(alias.encode('utf-8'))
            else:
                print(msg)
        except Exception as e:
            client.close()
            break

## Client send method that handles the client sending messages through the server
def clientsend():
    ## Reads the inputted message from the respective client before encoding and sending it over the socket to the server
    while True:
        msg = f'{alias}: {input("")}'
        client.send(msg.encode('utf-8'))

## Creates a thread to actively receive messages from the server
receivethread = threading.Thread(target = clientreceive)
receivethread.start()

## Creates a thread to actively send messages to the server
sendthread = threading.Thread(target = clientsend)
sendthread.start()