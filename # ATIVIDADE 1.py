# ATIVIDADE 1
#lista_nome = input("Digite o seu nome :")
#dividir_nome = lista_nome.split()
#for nome in dividir_nome :
#    print(nome[0])

# ATIVIDADE 2
palavra_forca = input("Digite a palavra da forca: ").lower()
dica_forca = input("Digite a dica da forca: ")
#Não Da para limpar o terminal , so empura para baixo para não revelar
print("\n" * 50)
acerto_chances = 8
espaco = ["_"] * len(palavra_forca)
letras_usadas = []

while "_" in espaco and acerto_chances > 0:

    print("\nPalavra:", " ".join(espaco))
    print("Dica:", dica_forca)
    print("Chances restantes:", acerto_chances)
    print("Letras usadas:", ", ".join(letras_usadas))

    opcao_letra = input("Digite uma letra: ").lower()

    if opcao_letra in letras_usadas:
        print("Você já tentou essa letra!")
        continue
    letras_usadas.append(opcao_letra)

    if opcao_letra in palavra_forca:
        for i in range(len(palavra_forca)):
            if palavra_forca[i] == opcao_letra:
                espaco[i] = opcao_letra
        print("Acertou!")
    else:
        acerto_chances -= 1
        print("Errou!")


if "_" not in espaco:
    print("\n Parabéns! Você acertou a palavra:", palavra_forca)
else:
    print("\n Suas chances acabaram! A palavra era:", palavra_forca)