import random

caracteres = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
comprimento_da_senha = int(input("Digite o comprimento da senha: "))
senha = ""

for i in range(comprimento_da_senha):
    senha += random.choice(caracteres)

print("Sua senha é: " + senha)
