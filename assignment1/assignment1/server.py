#!/usr/bin/env python3
"""
CS 352 Internet Technology - Project 1
TCP Socket Server Implementation

Server functionality:
1. Binds to assigned port
2. Accepts client connections
3. Sends welcome message
4. Receives messages from client
5. Processes: swapcase() then reverse()
6. Sends processed message back
7. Writes output to out-proj.txt
"""

import socket
import sys

def process_message(message):
    """
    Process the message by:
    1. Swapping case (UPPER -> lower, lower -> UPPER)
    2. Reversing the entire string
    
    Example: "HELLO world" -> "dlrow OLLEH" -> "DLROw olleh"
    """
    # Step 1: Swap the case
    swapped = message.swapcase()
    # Step 2: Reverse the string
    reversed_message = swapped[::-1]
    return reversed_message


def main():
    # Server configuration
    HOST = ''  # Empty string means bind to all available interfaces
    PORT = 50007  # Default port - replace with your assigned port if different
    
    print("=" * 60)
    print("CS 352 - TCP Socket Server")
    print("=" * 60)
    
    # Create TCP socket
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("[S]: Server socket created")
    except socket.error as err:
        print(f'[S]: Socket creation error: {err}')
        sys.exit(1)
    
    # Allow socket address reuse (helpful during development)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # Bind to address and port
        server_binding = (HOST, PORT)
        server_socket.bind(server_binding)
        print(f"[S]: Server bound to port {PORT}")
        
        # Get server information
        host_name = socket.gethostname()
        print(f"[S]: Server host name is {host_name}")
        
        try:
            localhost_ip = socket.gethostbyname(host_name)
            print(f"[S]: Server IP address is {localhost_ip}")
        except:
            print(f"[S]: Server IP address is 127.0.0.1 (localhost)")
        
        # Start listening for connections
        server_socket.listen(5)
        print("[S]: Server is listening for connections...")
        print("=" * 60)
        
        # Open output file for writing
        with open('out-proj.txt', 'w') as output_file:
            # Accept client connection
            client_socket, client_address = server_socket.accept()
            print(f"[S]: Got a connection request from a client at {client_address}")
            
            # Send welcome message
            welcome_msg = "Welcome to CS 352!"
            client_socket.send(welcome_msg.encode('utf-8'))
            print(f"[S]: Sent welcome message: '{welcome_msg}'")
            print("-" * 60)
            
            # Receive and process messages from client
            message_count = 0
            while True:
                try:
                    # Receive data from client
                    data = client_socket.recv(1024)
                    
                    # Check if connection closed
                    if not data:
                        print("[S]: Client closed connection")
                        break
                    
                    # Decode the message
                    received_message = data.decode('utf-8').strip()
                    
                    if not received_message:
                        break
                    
                    message_count += 1
                    print(f"[S]: Message {message_count} received from client:")
                    print(f"     Original: '{received_message}'")
                    
                    # Process the message (swap case + reverse)
                    processed_message = process_message(received_message)
                    print(f"     Processed: '{processed_message}'")
                    
                    # Write to output file
                    output_file.write(processed_message + '\n')
                    output_file.flush()  # Ensure immediate write to disk
                    
                    # Send processed message back to client
                    client_socket.send(processed_message.encode('utf-8'))
                    print(f"     Sent back to client")
                    print("-" * 60)
                    
                except socket.error as e:
                    print(f"[S]: Socket error: {e}")
                    break
                except Exception as e:
                    print(f"[S]: Error: {e}")
                    break
            
            # Close client connection
            client_socket.close()
            print(f"[S]: Processed {message_count} messages")
            print(f"[S]: Output written to 'out-proj.txt'")
            print("[S]: Client connection closed")
    
    except socket.error as err:
        print(f'[S]: Socket error: {err}')
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[S]: Server interrupted by user")
    except Exception as e:
        print(f"[S]: Unexpected error: {e}")
    finally:
        # Clean up
        server_socket.close()
        print("[S]: Server socket closed")
        print("=" * 60)


if __name__ == "__main__":
    main()
