# Maiúsculas frases
# Filtrar só as letras maiúsculas e juntá-las na ordem em que aparecem.

def maiusculas(frase):
    nfrase = ""
    for i in frase:
        if 65 <= ord(i) and ord(i) <= 90:
            nfrase += i
    return nfrase