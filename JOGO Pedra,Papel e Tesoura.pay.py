import random

print("+---------------------------------------+")
print("Bem-vindo ao jogo Pedra, Papel e Tesoura!")
print("+---------------------------------------+")

ESCOLHA = [
    "Pedra",
    "Papel",
    "Tesoura"
]
print("\n--- ESCOLHA ---")

for numero, escolha in enumerate(ESCOLHA, 1):
    print(f"{numero} - {escolha}")

escolha_jogador = int(input("DIGITE O NÚMERO DA SUA ESCOLHA: "))

escolha_computador = random.randint(1, 3)

if escolha_jogador == escolha_computador:
    print("EMPATE!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
elif escolha_jogador == 1 and escolha_computador == 3:
    print("VOCÊ VENCEU!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
elif escolha_jogador == 2 and escolha_computador == 1:
    print("VOCÊ VENCEU!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
elif escolha_jogador == 3 and escolha_computador == 2:
    print("VOCÊ VENCEU!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
elif escolha_jogador == 1 and escolha_computador == 2:
    print("VOCÊ PERDEU!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
elif escolha_jogador == 2 and escolha_computador == 3:
    print("VOCÊ PERDEU!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
elif escolha_jogador == 3 and escolha_computador == 1:
    print("VOCÊ PERDEU!")
    print(f"ESCOLHA DO COMPUTADOR: {ESCOLHA[escolha_computador - 1]}")
else:
    print("ESCOLHA INVÁLIDA!")