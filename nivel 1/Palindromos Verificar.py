texto_original = input("Escribe una palabra o frase:")
texto = texto_original.lower()
texto_limpio = ""
for caracter in texto:
    if caracter.isalnum(): 
        texto_limpio = texto_limpio + caracter

texto_invertido = texto_limpio[::-1]

if texto_limpio == texto_invertido:
    print(f"'{texto_original}' SÍ es un palíndromo.")
else:
    print(f"'{texto_original}' NO es un palíndromo.")