from Crypto.Cipher import AES

key = b'1234567890123456'
text = b'Hello12345678901'

cipher = AES.new(key, AES.MODE_ECB)
enc = cipher.encrypt(text)
dec = cipher.decrypt(enc)

print("Encrypted:", enc)
print("Decrypted:", dec)
