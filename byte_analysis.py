
messages = [
    b"HELLO",
    b"HELLO WORLD",
    b"TCP RAW BYTES",
    b"12345",
    bytes([65, 66, 67, 68])
]

for message in messages:
    print("\nOriginal message:", message)
    print("Byte length:", len(message))
    print("Hexadecimal:", message.hex())
    print("Individual bytes:", list(message))
