CENG101 Client-Server Ödevi

Ad Soyad : Emine Zeynep Bakan
Öğrenci No : 260444001

Nasıl çalıştırılır?

İki ayrı terminal açın. 
1. terminale "python server.py" yazın. 
2. terminale "python client.py" yazın.

Video: video.mp4


Sunucu tarafında bind, listen ve accept ne işe yarar?

bind, sunucuyu '127.0.0.1' adresine ve 5000 portuna bağlar. listen, client'tan gelecek bağlantıları beklemeye başlar. accept, bir istemci bağlanana kadar bekler ve gelen bağlantıyı kabul eder. Ardından sunucu sayıları alır, toplar ve sonucu client'a döndürür.

İstemci, sunucu çalışmıyorken bağlanmaya çalışırsa ne olur?

ConnectionRefusedError alınır çünkü 5000 portunda bağlantı bekleyen bir program olmadığından bilgisayar bağlantıyı reddediyor.

Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?

Sunucu tek thread olduğu için ilk istemcinin bağlantısı kapanana kadar ikinci istemci bekliyor.