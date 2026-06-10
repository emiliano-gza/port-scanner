import socket
import sys

def scan_puertos(host, ports):
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        if result == 0:
            try:
                servicio = socket.getservbyport(port)
            except OSError:
                servicio = "desconocido"
            print(f"Puerto {port} ({servicio}) abierto")
        sock.close()

scan_puertos("127.0.0.1", range(1, 1025))
