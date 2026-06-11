# 816044402 
# DILLON GANPAT 
# INFO 2604- INFORMATION SYSTEM SECURITY 
# ASSIGNMENT 1

import socket

HOST = 'localhost'
KEY_PORT = 3500
DATA_PORT = 3501
SECRET_WORD = "SECRETKEY"

def receive(port):
    sock = socket.socket()
    sock.bind((HOST, port))
    sock.listen(1)
    conn, addr = sock.accept()
    

    data = b""

    while True:

        chunk = conn.recv(4096)
        if not chunk:
            break
        data += chunk
    
    conn.close()
    sock.close()

    return data

print("Waiting for key on port 3500...")
encrypted_key = receive(KEY_PORT)
print("Key Secured")

print("Waiting for file on port 3501...")

encrypted_file = receive(DATA_PORT)
print("Recieved file")

secret_bytes = SECRET_WORD.encode('latin-1')

otp_key = bytes([(encrypted_key[i] - secret_bytes[i % len(secret_bytes)]) % 256 
                 for i in range(len(encrypted_key))])
print("Decrypted OTP key")

original_data = bytes([encrypted_file[i] ^ otp_key[i] for i in range(len(encrypted_file))])
print("Decrypted file")



with open("Zelenskyy_restored.dat", "wb") as f:
    f.write(original_data)
print("Saved restored file")

print("\n" + "="*50)
print("DECODED MESSAGE:")

print("="*50)
print(original_data.decode('utf-8'))


print("\nSuccessful")