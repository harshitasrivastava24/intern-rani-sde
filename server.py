
import socket
import ssl

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


server.bind(("127.0.0.1", 5000))
server.listen(1)

print("Server is waiting for a connection...")

# Configure TLS server
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.minimum_version = ssl.TLSVersion.TLSv1_3
context.maximum_version = ssl.TLSVersion.TLSv1_3

context.load_cert_chain(
    certfile="certs/server.crt",
    keyfile="certs/server.key"
)

# Accept the TCP connection
conn, addr = server.accept()
print("TCP connection established with:", addr)

try:
    # Upgrade TCP connection to TLS
    with context.wrap_socket(conn, server_side=True) as tls_conn:

        print("TLS Version:", tls_conn.version())
        print("Cipher:", tls_conn.cipher())

        data = tls_conn.recv(1024)

        print("Received data:", data)
        print("Hexadecimal:", data.hex())
        print("Decoded message:", data.decode())

        tls_conn.sendall(b"ACKNOWLEDGED")

finally:
    server.close()


