
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))
server.listen(1)

print("Server is waiting for a connection...")

conn, addr = server.accept()
print("Connected to:", addr)

data = conn.recv(1024)

print("Received data:", data)
print("Hexadecimal:", data.hex())
print("Decoded message:", data.decode())

conn.sendall(b"ACKNOWLEDGED")

conn.close()
server.close()
