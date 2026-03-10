import random
numero_secreto = random.randint(1, 100)

print("\nBem-vindo ao mistério do número secreto")
print("\nVocê terá que adivinhar qual número nosso computador chefe está pensando")
print("O número está entre 1 a 100")
print("Você tem tentativas ilimitadas até acertar!")

tentativa = 0

while True:
    palpite = int(input("\nQual é seu palpite, meu caro jogador? "))
    tentativa += 1  

    if palpite == numero_secreto:
        print("🎉 Você acertou! Que adivinhador!")
        print(f"👉 Você precisou de {tentativa} tentativas.")
        break
    elif palpite > numero_secreto:
        print("Hmmm... O número é menor ein.")
    else:
        print("Um pouquinho mais...")
