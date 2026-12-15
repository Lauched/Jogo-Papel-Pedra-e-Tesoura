import random

print("+---------------------------------------+")
print("Bem-vindo ao jogo Pedra, Papel e Tesoura!")
print("+---------------------------------------+")
print("--- ESCOLHA ---")
ESCOLHA = ["Pedra", "Papel", "Tesoura"]
for numero, escolha in enumerate(ESCOLHA, 1):
    print(f"{numero} - {escolha}")

escolha_jogador = input("DIGITE O NÚMERO DA SUA ESCOLHA: ")

if escolha_jogador not in ["1", "2", "3"]:
    print("ESCOLHA INVÁLIDA!")

else:
    escolha_jogador = int(escolha_jogador)
    escolha_computador = random.randint(1, 3)

    print(f"SUA ESCOLHA: {ESCOLHA[escolha_jogador - 1]}")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")

    if escolha_jogador == escolha_computador:
        print("EMPATE!")

    elif (
        (escolha_jogador == 1 and escolha_computador == 3)
        or (escolha_jogador == 2 and escolha_computador == 1)
        or (escolha_jogador == 3 and escolha_computador == 2)
    ):
        print("VOCÊ VENCEU!")

    else:
        print("VOCÊ PERDEU!")
