"""
Bank Network - Socket Programming Server
=========================================
Simulates a bank server that accepts client connections,
receives transaction messages, and sends acknowledgements.

Project: Bank Networking (Cisco Packet Tracer + Wireshark + Socket Programming)
Authors: Pulipati Kushank (CSE20132), Roshan Vasu (CSE20141), Rupak NS (CSE20142)
Institution: Amrita School of Engineering, Bangalore
"""

import socket


def start_server(host=None, port=12345):
    """Start the bank network server."""
    # Create a TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allow port reuse (useful when restarting server quickly)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Use local hostname if no host specified
    if host is None:
        host = socket.gethostname()

    # Bind socket to host and port
    server_socket.bind((host, port))

    # Start listening — queue up to 5 connections
    server_socket.listen(5)

    print("=" * 50)
    print("  BANK NETWORK SERVER")
    print("=" * 50)
    print(f"  Host : {host}")
    print(f"  Port : {port}")
    print("  Waiting for client connections...")
    print("=" * 50)

    try:
        while True:
            # Accept an incoming connection
            client_socket, client_address = server_socket.accept()
            print(f"\n[+] Connected to client: {client_address}")

            try:
                # Receive data from the client (max 1024 bytes)
                data = client_socket.recv(1024).decode()
                print(f"[>] Received from client: {data}")

                # Send acknowledgement back
                ack_message = f"ACK: Transaction '{data}' received by Bank Server."
                client_socket.send(ack_message.encode())
                print(f"[<] Sent ACK to client.")

            except Exception as e:
                print(f"[!] Error handling client: {e}")
            finally:
                client_socket.close()
                print(f"[-] Connection with {client_address} closed.")

    except KeyboardInterrupt:
        print("\n[!] Server shutting down gracefully...")
    finally:
        server_socket.close()
        print("[!] Server socket closed.")


if __name__ == "__main__":
    start_server()
