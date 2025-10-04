#!/usr/bin/env python3
"""
CS 352 Internet Technology - Project 1
TCP Socket Client Implementation

Client functionality:
1. Reads lines from in-proj.txt
2. Connects to server
3. Receives welcome message
4. Sends each line to server
5. Receives and displays processed response
"""

import socket
import sys
import os

def main():
    # Server configuration
    HOST = 'localhost'  # For local testing. Change to server IP for remote testing
    PORT = 50007  # Must match server port
    
    # Input file
    INPUT_FILE = 'in-proj.txt'
    
    print("=" * 60)
    print("CS 352 - TCP Socket Client")
    print("=" * 60)
    
    # Check if input file exists
    if not os.path.exists(INPUT_FILE):
        print(f"[C]: ERROR - Input file '{INPUT_FILE}' not found!")
        print(f"[C]: Please ensure '{INPUT_FILE}' is in the current directory")
        sys.exit(1)
    
    # Create client socket
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("[C]: Client socket created")
    except socket.error as err:
        print(f'[C]: Socket creation error: {err}')
        sys.exit(1)
    
    try:
        # Get server address
        try:
            server_ip = socket.gethostbyname(HOST)
            print(f"[C]: Connecting to server at {server_ip}:{PORT}")
        except:
            print(f"[C]: Connecting to server at {HOST}:{PORT}")
            server_ip = HOST
        
        # Connect to server
        server_address = (server_ip, PORT)
        client_socket.connect(server_address)
        print(f"[C]: Connected to server successfully")
        print("=" * 60)
        
        # Receive welcome message from server
        welcome_data = client_socket.recv(1024)
        welcome_message = welcome_data.decode('utf-8')
        print(f"[C]: Data received from server: {welcome_message}")
        print("=" * 60)
        
        # Read input file and send each line
        with open(INPUT_FILE, 'r') as input_file:
            lines = input_file.readlines()
            
        print(f"[C]: Read {len(lines)} lines from '{INPUT_FILE}'")
        print("-" * 60)
        
        line_count = 0
        for line in lines:
            # Remove trailing newline/carriage return but keep other whitespace
            line = line.rstrip('\n\r')
            
            # Skip empty lines
            if not line:
                continue
            
            line_count += 1
            print(f"[C]: Line {line_count}:")
            print(f"     Sent to server: '{line}'")
            
            # Send line to server
            try:
                client_socket.send(line.encode('utf-8'))
                
                # Receive processed response
                response_data = client_socket.recv(1024)
                response_message = response_data.decode('utf-8')
                
                print(f"     Received from server: '{response_message}'")
                print(f"     Transformation: '{line}' → '{response_message}'")
                print("-" * 60)
                
            except socket.error as e:
                print(f"[C]: Error during send/receive: {e}")
                break
        
        print(f"[C]: Successfully processed {line_count} lines")
        print("=" * 60)
        
    except socket.error as err:
        print(f'[C]: Connection error: {err}')
        print(f'[C]: Make sure the server is running first!')
        sys.exit(1)
    except FileNotFoundError:
        print(f"[C]: Error - Could not open '{INPUT_FILE}'")
        sys.exit(1)
    except Exception as e:
        print(f"[C]: Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        # Close socket
        client_socket.close()
        print("[C]: Client socket closed")


if __name__ == "__main__":
    main()
