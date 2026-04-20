from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# --- 步驟 1：產生一對金鑰 (公鑰與私鑰) ---
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

# --- 步驟 2：使用公鑰加密 ---
# 想像這是老師給全班的「鎖頭」
message = "8O6FVPMVL1TQqEx73Fm1NOiNnRXr77YTIVG1aKUVUd4=".encode()
encrypted = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f"被鎖住的樣子: {encrypted.hex()}...")

# --- 步驟 3：使用私鑰解密 ---
# 只有擁有鑰匙的人(老師)能打開
original_message = private_key.decrypt(
    encrypted,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f"解開後的內容: {original_message.decode()}")