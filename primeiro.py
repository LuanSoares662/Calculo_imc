# Projeto : IMC
# Autor: Luan Soares

nome = input("Digite seu nome: ")
peso = float(input("Digite seu Peso"))
altura = float(input("Digite sua altura"))
imc = peso / (altura * altura)
print("Seu IMC é: ", imc)
print(f"Senhor (a) {nome} Seu imc é: {imc: .2f}")   
if imc < 18.5:
    print('Abaixo do peso normal')
elif imc <= 24.9:
    print('peso normal')
elif imc <= 29.9:
    print('sobrepeso')
elif imc <= 34.9:
    print('obesidade I')
elif imc <= 39.9:
    print('obesidade II') 
else:
    print('Obesidade III')   

     