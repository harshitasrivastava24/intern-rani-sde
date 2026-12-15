
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

message = b"HELLO"

client.sendall(message)

print("Sent:", message)
print("Hexadecimal:", message.hex())

response = client.recv(1024)

print("Server response:", response.decode())

client.close()

