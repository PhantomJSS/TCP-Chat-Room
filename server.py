## The following program is the server side of a TCP Chat Room that takes in incoming connections and creates a chat room for clients

## Import the necessary libraries
import threading
import socket

## Sets the default host IP address (Localhost) and port number to listen on
host = '127.0.0.1'
port = 60000

## Creates the socket with IPv4 addressing and TCP connection before binding the socket to a port and listening for connections
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

## List that stores the clients that are connected and their aliases
clients = []
aliases = []

## Broadcast method that displays the client message to all clients in the chat room
def broadcast(msg):
    for client in clients:
        client.send(msg)

## Remove client method that removes a disconnected client and their alias from the server list before broadcasting to all other members in the chat room
def removeclient(client):
    if client in clients:
        index = clients.index(client)
        clients.remove(client)
        client.close()

        alias = aliases[index]
        aliases.remove(alias)
        broadcast(f'The alias {alias} has left the chat room'.encode('utf-8'))


## Client handler method that receives messages from a client
def clienthandler(client):
    while True:
        ## Broadcasts the received message
        try:
            msg = client.recv(1024)

            ## If the message is empty, assume the client disconnected
            if not msg:
                removeclient(client)
                break
            
            ## Else if the client types out the 'exit' message, disconnect the client
            elif msg.strip().lower() == "exit":
                removeclient(client)
                break

            else:
                broadcast(msg)

        ## If an error occurs (i.e. Client disconnects), the remove client method is invoked
        except Exception as e:
            removeclient(client)
            break

## Receive method that waits for connection attempts from clients
def receive():
    while True:
        print('Server is running and actively listening for connections')

        ## Accepts the clients socket and before attemping to establish a connection and requests an alias
        client, address = server.accept()
        print(f'Connection is being established with {str(address)}')
        client.send('Alias?'.encode('utf=8'))
        alias = client.recv(1024)

        ## Stores the alias and client in the server list before broadcasting the client has joined the chat room, starting a new thread to handle the messages for that client
        aliases.append(alias)
        clients.append(client)
        print(f'The alias of the client is {alias}'.encode('utf-8'))

        broadcast(f'The alias {alias} has connected to the chat room'.encode('utf-8'))
        client.send('You are now connected to the chat room'.encode('utf-8'))

        thread = threading.Thread(target = clienthandler, args=(client,))
        thread.start()

## Main method that runs the server and listens for connections
if __name__ == "__main__":
    receive()