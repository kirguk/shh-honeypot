import sys
sys.path.append(".")
import socket
import paramiko
import time
from database import Session, engine, AttackLog

class MySSHServer(paramiko.ServerInterface):
    def __init__(self,client_addr):
        self.client_addr = client_addr

    def check_auth_password(self, username, password):
        ip = self.client_addr[0]
        print(f"Try of entering ip:{ip} user:{username} / {password}")
        with Session(engine) as session:
            log = AttackLog(ip = ip, username=username, password=password)
            session.add(log)
            session.commit()
        return paramiko.AUTH_FAILED


host_key = paramiko.RSAKey.generate(2048)
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)
sock.bind(('0.0.0.0', 2222))
sock.listen(1000)

while True:
    try:
        client, addr = sock.accept()
        server = MySSHServer(addr)
        transport = paramiko.Transport(client)
        transport.add_server_key(host_key)
        transport.start_server(server = server)
        time.sleep(3)
    except Exception as e:
        print(f"Error: {e}")
        continue



