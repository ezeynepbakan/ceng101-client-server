import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))

# Welcome message & 1st number
sayi1 = input(client.recv(1024).decode())
client.sendall(sayi1.encode())

# 2nd number
sayi2 = input(client.recv(1024).decode())
client.sendall(sayi2.encode())

# result
print(client.recv(1024).decode())
client.close()
