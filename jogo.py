
palavra = "PYTHON"

letras_descobertas = []
letras_utilizadas = []

erros = 0
limite_erros = 6

print("=" * 35)
print("       JOGO DE ADIVINHACAO")
print("=" * 35)

while erros < limite_erros:

    print("\nPalavra: ", end="")

    for letra in palavra:
        if letra in letras_descobertas:
            print(letra, end=" ")
        else:
            print("_", end=" ")

    print(f"\nErros: {erros}/{limite_erros}")

    if len(letras_descobertas) == len(set(palavra)):
        break

    palpite = input("Digite uma letra: ").upper()

    if len(palpite) != 1 or not palpite.isalpha():
        print("Digite apenas uma letra!")
        continue

    if palpite in letras_utilizadas:
        print("Você já utilizou essa letra!")
        continue

    letras_utilizadas.append(palpite)

    if palpite in palavra:
        print("Parabéns! Você acertou!")
        letras_descobertas.append(palpite)
    else:
        print("Você errou!")
        erros += 1

print("\n" + "=" * 35)

if len(letras_descobertas) == len(set(palavra)):
    print("PARABÉNS! VOCÊ VENCEU!")
else:
    print("QUE PENA! VOCÊ PERDEU!")

print(f"A palavra secreta era: {palavra}")

print("=" * 35)

#A utilização do len() para a verificação se foi digitado apenas uma letra e isalpha() verifica se é uma letra, e noa um número.
