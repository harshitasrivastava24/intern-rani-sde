
import socket
import ssl

# Configure TLS client
context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context.minimum_version = ssl.TLSVersion.TLSv1_3
context.maximum_version = ssl.TLSVersion.TLSv1_3

# Trust our server certificate
context.load_verify_locations(cafile="certs/server.crt")

# Create TCP connection
client = socket.create_connection(("127.0.0.1", 5000))

# Upgrade TCP connection to TLS
with context.wrap_socket(
    client,
    server_hostname="localhost"
) as tls_client:

    print("TLS connection established!")
    print("TLS Version:", tls_client.version())
    print("Cipher:", tls_client.cipher())

    message = b"HELLO"

    tls_client.sendall(message)

    print("Sent:", message)

    response = tls_client.recv(1024)

    print("Server response:", response.decode())
