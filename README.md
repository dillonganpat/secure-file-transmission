# Secure File Transmission 🔐

Secure sender-receiver file transmission system using OTP encryption and the Extended Vigenère cipher, implemented with Python socket programming.

## How It Works
- **Sender** encrypts a file using a randomly generated One-Time Pad (OTP)
- The OTP key is then encrypted using an Extended Vigenère cipher (full 256-character ASCII)
- Encrypted key is sent over Port 3500, encrypted file over Port 3501
- **Receiver** decrypts the OTP key, then uses it to decrypt the original file

## Tech Stack
Python · Socket Programming · OTP Encryption · Extended Vigenère Cipher

## 🚀 Setup
1. Run `python Receiver_B.py` first to start listening
2. In a separate terminal run `python Sender_A.py`
3. Receiver will decrypt and restore the original file
