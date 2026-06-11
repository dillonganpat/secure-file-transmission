# 816044402 
# DILLON GANPAT 
# INFO 2604- INFORMATION SYSTEM SECURITY 
# ASSIGNMENT 1

import socket
import random

HOST = 'localhost'
KEY_PORT = 3500

DATA_PORT = 3501
SECRET_WORD = "SECRETKEY"

with open("Zelenskyy1.dat", "rb") as f:
    original_data = f.read()

print("Read Zelenskyy1.dat")


otp_key = bytes([random.randint(0, 255) for _ in range(len(original_data))])

print("Generated OTP key")


encrypted_data = bytes([original_data[i] ^ otp_key[i] for i in range(len(original_data))])
print("Encrypted with OTP")

with open("Zelenskyy2.dat", "wb") as f:
    f.write(encrypted_data)
print("Saved as Zelenskyy2.dat")

secret_bytes = SECRET_WORD.encode('latin-1')
encrypted_otp_key = bytes([(otp_key[i] + secret_bytes[i % len(secret_bytes)]) % 256 
                           
                    for i in range(len(otp_key))])
print("Encrypted OTP key with Vigenère")

key_socket = socket.socket()
key_socket.connect((HOST, KEY_PORT))

key_socket.sendall(encrypted_otp_key)
key_socket.close()
print("Sent key to port 3500")

data_socket = socket.socket()
data_socket.connect((HOST, DATA_PORT))
data_socket.sendall(encrypted_data)
data_socket.close()

print("Sent file to port 3501")

print("Sender done!")