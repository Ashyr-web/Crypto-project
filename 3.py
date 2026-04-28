import hashlib
import os
import hmac

def generate_salt():
    return os.urandom(16)

def hash_password(password, salt):
    password_bytes = password.encode('utf-8')
    return hashlib.sha256(salt + password_bytes).hexdigest()

def register(password):
    salt = generate_salt()
    hashed = hash_password(password, salt)
    return salt.hex(), hashed

def login(input_password, salt_hex, stored_hash):
    salt = bytes.fromhex(salt_hex)
    input_hash = hash_password(input_password, salt)
    return hmac.compare_digest(input_hash, stored_hash)


password = "qwerty123"

salt, stored_hash = register(password)

print("Соль:", salt)
print("Хеш:", stored_hash)

print("Правильный пароль:", login("qwerty123", salt, stored_hash))
print("Неправильный пароль:", login("123456", salt, stored_hash))

p1 = "123456"
p2 = "123456"

h1 = hashlib.sha256(p1.encode()).hexdigest()
h2 = hashlib.sha256(p2.encode()).hexdigest()

print("\nБез соли одинаковые?", h1 == h2)

salt1 = generate_salt()
salt2 = generate_salt()

h1 = hash_password(p1, salt1)
h2 = hash_password(p2, salt2)

print("С солью одинаковые?", h1 == h2)