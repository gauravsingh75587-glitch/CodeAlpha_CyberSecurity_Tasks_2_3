
import socket
from datetime import datetime

def network_sniffer():
    print("===== BASIC NETWORK SNIFFER =====")

    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)

        print("Hostname:", hostname)
        print("IP Address:", ip)
        print("Date:", datetime.now())
        print("Network information collected successfully.")

    except socket.error as e:
        print("Error:", e)

if __name__ == "__main__":
    network_sniffer()
  
