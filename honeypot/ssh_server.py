import socket 
import paramiko

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = 'localhost'
port = 2222

 try:
     s.bind((host, port))
     print(f"Socket binded to port {port}")
     s.listen(5)
     print(f"Socket is listening on port:{port}")
except socket.error as msg:
    print(f'Bind failed')
    s.close()


client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
        hostname='localhost',
        username='user'
        password='pass',
        sock=soc
)
