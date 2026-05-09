import sys
sys.path.append(".")
import socket
import paramiko
import time
from database import Session, engine, AttackLog
from geo.lookup import get_geo
import os
import threading
KEY_FILE = "host_key.pem"


if os.path.exists(KEY_FILE):
    host_key = paramiko.RSAKey.from_private_key_file(KEY_FILE)
    print("Loaded existed key")
else:
    host_key = paramiko.RSAKey.generate(2048)
    host_key.write_private_key_file(KEY_FILE)
    print("Created a new key")


class MySSHServer(paramiko.ServerInterface):
    def __init__(self,client_addr):
        self.client_addr = client_addr

    def check_auth_password(self, username, password):
        ip = self.client_addr[0]
        geo = get_geo(ip)
        country = geo["country"]
        city = geo["city"]
        print(f"Try of entering ip:{ip} user:{username} / {password},{country},{city}")
        print(f"lat: {geo.get('lat', 0)} ,lon: {geo.get('lon',0)}")
        with Session(engine) as session:
            log = AttackLog(ip = ip, username=username, password=password,country = country, city = city)
            session.add(log)
            session.commit()
        return paramiko.AUTH_FAILED


sock = socket.socket(socket.AF_INET,  socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)
sock.bind(('0.0.0.0', 2222))
sock.listen(1000)


def handle_client(client, addr):
    try:
        server = MySSHServer(addr)
        transport = paramiko.Transport(client)
        transport.add_server_key(host_key)
        transport.start_server(server = server)
        time.sleep(3)
        transport.close()
    except Exception as e:
        if "Error reading SSH protocol banner" not in str(e):
            print(f"Error: {e}")

while True:
    try:
        client, addr = sock.accept()
        t = threading.Thread(target=handle_client, args=(client, addr))
        t.daemon = True
        t.start()
    except Exception as e:
        print(f"Accept error: {e}")

