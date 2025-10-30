import secrets
import string
from cryptography.fernet import Fernet

# Génère une clé de chiffrement (à sauvegarder en lieu sûr)
def generate_key():
    return Fernet.generate_key()

# Génère un mot de passe sécurisé
def generate_password(length=12, use_uppercase=True, use_digits=True, use_symbols=True):
    characters = string.ascii_lowercase
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))

# Exemple d'utilisation
if __name__ == "__main__":
    print(generate_password())
import sqlite3
from cryptography.fernet import Fernet

# Initialise la base de données et la clé de chiffrement
def init_db(key):
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS passwords
                 (service TEXT PRIMARY KEY, username TEXT, password TEXT)''')
    conn.commit()
    conn.close()
    with open('secret.key', 'wb') as key_file:
        key_file.write(key)

# Charge la clé de chiffrement
def load_key():
    return open('secret.key', 'rb').read()

# Chiffre un mot de passe
def encrypt_password(password, key):
    f = Fernet(key)
    return f.encrypt(password.encode()).decode()

# Déchiffre un mot de passe
def decrypt_password(encrypted_password, key):
    f = Fernet(key)
    return f.decrypt(encrypted_password.encode()).decode()

# Sauvegarde un mot de passe
def save_password(service, username, password, key):
    encrypted_password = encrypt_password(password, key)
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO passwords VALUES (?, ?, ?)",
              (service, username, encrypted_password))
    conn.commit()
    conn.close()

# Récupère un mot de passe
def get_password(service, key):
    conn = sqlite3.connect('passwords.db')
    c = conn.cursor()
    c.execute("SELECT password FROM passwords WHERE service=?", (service,))
    result = c.fetchone()
    conn.close()
    if result:
        return decrypt_password(result[0], key)
    return None
