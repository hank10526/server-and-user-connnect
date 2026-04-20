import tkinter as tk
from tkinter import messagebox
import socket
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

def send_to_server():
 msg = entry.get()
 if not msg:
   return
 try:
   client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   # 練習時填 '127.0.0.1'，上課時填老師電腦 IP
   client.connect(('120.110.117.165', 9999))
   echo_data = client.recv(1024)
   #還原老師的RSA公鑰
     #還原老師的RSA公鑰
   server_pub_key = serialization.load_pem_public_key(echo_data)#step 1 get svr public key


  
   key = Fernet.generate_key() 
   cipher_suite = Fernet(key)# AES key 



   encrypted = server_pub_key.encrypt(
    key,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
      )#AES key 
   client.send(encrypted)
   s = "411322419 林憲墉"
   Acipher_text = cipher_suite.encrypt(s.encode()) 
   client.send(Acipher_text )



   
   messagebox.showinfo("傳送成功", f"老師回傳：\n{serialization}")
   client.close()
 except Exception as e:
   messagebox.showerror("連線失敗", f"無法連到老師電腦：{e}")

   
root = tk.Tk()
root.title("特務通訊機 v1.0")
root.geometry("300x150") # 設定視窗大小

label = tk.Label(root, text="請輸入給老師的密令：", pady=10)
label.pack()

entry = tk.Entry(root, width=30)
entry.pack(pady=5)


btn = tk.Button(root, text=" 發射訊息", command=send_to_server, bg="lightblue")
btn.pack(pady=10)

root.mainloop()