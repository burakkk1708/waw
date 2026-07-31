meme_sozlugu = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL": "ROFL bir şakaya karşılıktır, LOL gibidir",
            "GLHF":"iyi şanslar ve iyi eğlenceler",
            "NT":"Nice try yani iyi deneme",
            "LMAO":"Bir şeyin çok komik ve aşırı eğlenceli olduğunu belirtmek için kullanılır."
            }

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in meme_sozlugu.keys():
    print(meme_sozlugu[word])
else:
    print("Henüz bu kelimeye sahip değiliz... Ama üzerinde çalışıyoruz!")
