import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen(1)
print("Sunucu bekliyor...")

while True:
    client, adres = server.accept()
    print("İstemci bağlandı:", adres)

    # Welcome message & 1st question
    client.sendall("Hoş geldiniz!\nBirinci sayı: ".encode())
    sayi1 = float(client.recv(1024).decode())
    print("Birinci sayı:", sayi1)

    client.sendall("İkinci sayı: ".encode())
    sayi2 = float(client.recv(1024).decode())
    print("İkinci sayı:", sayi2)

    # calculation
    toplam = sayi1 + sayi2
    client.sendall(("Sonuç: " + str(toplam)).encode())
    print("Sonuç gönderildi:", toplam)

    client.close()
    print("Bağlantı kapandı.")
