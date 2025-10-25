import socket
import argparse
import sys

'''
send_message sending data to server
--makes a socket connection---sends the message-----gets a response back if server doesn't time out
----CLOSE
'''

def send_message(message, server_address, server_port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5) 
        print(f"Connecting to {server_address}:{server_port}...")
        sock.connect((server_address, server_port)) 
        print(f"Sending message: {repr(message)}") 
        sock.sendall(message.encode()) 
        response = sock.recv(1024).decode()
        print("Server response:") 
        print(response)
        sock.close()
        return response
    except socket.timeout:
        print("Server timeout.")
        return None
    except Exception as error:
        print(f"Error: {error}")
        return None

'''
runs the client
----gets args from termina; stdin
/register
/bridge and  /quit for end
'''

def main():
    ##INPUTS
    parser = argparse.ArgumentParser()
    parser.add_argument('--id', required=True, help="Client ID")## client name
    parser.add_argument('--port', required=True, type=int, help="Client port")  ## port for it
    parser.add_argument('--server', required=True, help="Server IP:port")  ## where the server is at
    args = parser.parse_args()

##details for this client
    client_name = args.id
    client_port = args.port
    server_ip, server_port = args.server.split(':')##spliting IP:port for server
    server_port = int(server_port)  ## port needs to be int ((FOR SOCKET))

    print(f"{client_name} running on 127.0.0.1:{client_port}")  
    print("Commands: /register, /bridge, /quit")

    ## looping take commands
    for line in sys.stdin:
        command = line.strip()
        if command == "/register":
            message = f"REGISTER\r\nclientID: {client_name}\r\nIP: 127.0.0.1\r\nPort: {client_port}\r\n\r\n"
            response = send_message(message, server_ip, server_port)##send to server
            if response:
                print(response)  
            else:
                print("No response from server. Please check server status or message formatting.")
        elif command == "/bridge": 
            ##bridge message
            message = f"BRIDGE\r\nclientID: {client_name}\r\n\r\n"
            response = send_message(message, server_ip, server_port)
            if response:
                print(response)
            else:
                print("No response from server. Please check server status or message formatting.")
        elif command == "/quit":  #
            print("Exiting.") 
            break 
        else:
            print("Invalid command.") ##this is for the bad inputs

if __name__ == "__main__":
    main()
