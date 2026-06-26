"""
Bank Network - Socket Programming Client
=========================================
Simulates a bank client that connects to the bank server
and sends transaction messages.

Project: Bank Networking (Cisco Packet Tracer + Wireshark + Socket Programming)
Authors: Pulipati Kushank (CSE20132), Roshan Vasu (CSE20141), Rupak NS (CSE20142)
Institution: Amrita School of Engineering, Bangalore
"""

import socket


def connect_to_server(host=None, port=12345, message="Hello from the client!"):
    """Connect to the bank server and send a transaction message."""
    # Create a TCP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Use local hostname if no host specified
    if host is None:
        host = socket.gethostname()

    print("=" * 50)
    print("  BANK NETWORK CLIENT")
    print("=" * 50)
    print(f"  Connecting to Server: {host}:{port}")
    print("=" * 50)

    try:
        # Connect to the server
        client_socket.connect((host, port))
        print(f"[+] Connected to server at {host}:{port}")

        # Send a transaction message
        client_socket.send(message.encode())
        print(f"[>] Sent to server: {message}")

        # Receive acknowledgement from the server
        data = client_socket.recv(1024).decode()
        print(f"[<] Received from server: {data}")

    except ConnectionRefusedError:
        print(f"[!] Connection refused. Is the server running on {host}:{port}?")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        client_socket.close()
        print("[-] Client socket closed.")


if __name__ == "__main__":
    # Example: Send a bank transaction message
    connect_to_server(message="Transfer: ACC123 -> ACC456 | Amount: $5000")
