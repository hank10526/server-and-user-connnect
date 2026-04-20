from cryptography.fernet import Fernet

# --- 步驟 1：產生一把暗號鑰匙 ---
# 在現實中，這把鑰匙要偷偷交給對方
key = Fernet.generate_key() 
print(f"我的秘密鑰匙: {key.decode()}")

# --- 步驟 2：初始化保險箱 ---
cipher_suite = Fernet(key)

# --- 步驟 3：加密訊息 ---(text=我的AES key)
text = "8O6FVPMVL1TQqEx73Fm1NOiNnRXr77YTIVG1aKUVUd4="
# .encode() 是把文字轉成電腦懂的格式
cipher_text = cipher_suite.encrypt(text.encode()) 
print(f"加密後的樣子: {cipher_text}")

# --- 步驟 4：解密訊息 ---
plain_text = cipher_suite.decrypt(cipher_text).decode()
print(f"解密還原後: {plain_text}")