import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#'0.0.0.0' 代表接受這台電腦所有網卡的連線

server.bind(('0.0.0.0', 9999))

server.listen(5)

print(" Server 已啟動，port：9999") 

while True:     

    # 4. 接受連線     

    conn, addr = server.accept()     

    print(f" 偵測到新連線：{addr}")
    
    # 5. 接收資料
    data = conn.recv(1024) # 接收 1024 bytes 的空間
    message = data.decode('utf-8') # 把位元翻譯成中文
    print(f" 收到訊息：{message}")
    
    # 6. Echo 
    reply = f"【Server Echo】我收到你說：{message}"
    conn.send(reply.encode('utf-8'))
    
    # 7. 掛電話
    conn.close()