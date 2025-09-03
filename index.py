# Você está desenvolvendo um programa em Python para calcular a soma 
# dos números pares dentro de um intervalo determinado pelo usuário. 
# O programa deve solicitar ao usuário que insira dois números inteiros, 
# representando o início e o fim do intervalo (inclusive).
# Utilize um loop 'for' para iterar sobre todos os números 
# no intervalo e somar apenas os números pares. Implemente a estrutura 
# 'else' para exibir uma mensagem indicando que não há números pares no intervalo, caso seja o caso.
# Ao final, exiba a soma dos números pares encontrados.


numero1 = int (input("Digite um número para iniciar o intervalo: "))
numero2 = int (input("Digite o segundo número para finalizar o intervalo: "))

soma = sum (i for i in range (numero1, numero2 +1) if i % 2 == 0)
if soma > 0:
    print(f' A soma dos numeros pares entre {numero1} e {numero2} é {soma}')
else:
    print ("Não há números pares nesse intervalo")
   

    