# nome= input ("Digite seu nome:")
# idade= int (input("Digite sua idade:"))
# print (f"Seu nome é", nome, "e você tem", idade, "anos")

#==================================================================================

# print('nome: ',nome, '\nIdade: ',idade)


#==================================================================================

# nome = "André Gabriel"
# idade = 30
# print (f'nome: {nome}- idade: {idade}') #usando f-string
# print ('nome:{}, idade: {}'.format(nome,idade)) #usando format
# print ('nome: %s, idade: %d' % (nome,idade)) #usando %s e %d
# mensagem = "Está é uma linha. \nEsta é outra linha."
# print (mensagem)

# mensagem_multipla = """Esta é a primeira linha.
# Esta é a segunda linha.
# Esta é a terceira linha."""
# print (mensagem_multipla)


#==================================================================================
# n1 = True
# n2 = False

# # operador AND
# res1 = n1 and n2
# print ("AND: ", res1)

# # operador OR
# res2 = n1 or n2
# print("OR: ",res2)

# #operador not
# res3 = not n1
# print("NOT: ",res3)

#==================================================================================

# idade = 15
# altura = 1.75

# resultado = (idade >= 18) and (altura >= 1.70)
# msg = 'pode participar do evento?' + str(resultado)
# print (msg)
#==================================================================================


#programa de disparo de alarme

# porta = 'a'
# janela = 'f'

# alarme = (porta == 'f') and (janela == 'a')

# msg = 'Disparar alarme? ' + str(alarme)
# print (msg) 

#==================================================================================

# n1 = 10
# n2 = 3

# #adição
# soma = n1 + n2
# print ("Soma: ", soma)
# #subtração
# sub = n1 - n2
# print ("Subtração: ", sub)
# #multiplicação
# mult = n1 * n2
# print ("Multiplicação: ", mult)
# #divisão
# div = n1 / n2
# print ("Divisão: ", div)
# #divisão inteira
# div_int = n1 // n2
# print ("Divisão Inteira: ", div_int)
# #módulo
# mod = n1 % n2
# print ("Módulo: ", mod)
# #exponenciação
# exp = n1 ** n2
# print ("Exponenciação: ", exp)

#==================================================================================

#ordem de execução - expressão
#1° parenteses ();
#2° exponenciação **
#3° multiplicação * e divisão 
#4° soma + e subtração 
#calc = 2 * (2*3) + 1
# calc =((2*(2+3))+1)
# print ("Resultado: ", calc)

#==================================================================================

# x = y = z = 0

# x = int (input("Digite o valor de x: "))
# y = int (input("Digite o valor de y: "))

# z = x + y

# print (f'A soma dos dois valores é:' , z)

#==================================================================================

# #atribuição=
# n1 = 3
# n2 = 2

# #igualdade relacionais
# #tem como resposta: true ou false

# #igaualdade ==
# res1 = (n1 == n2)
# print (res1)

# #diferença !=
# res2 = (n1 != n2)
# print (res2)
# #maior >
# res3 = (n1 > n2)
# print (res3)    
# #menor <
# res4 = (n1 < n2)
# print (res4)
# #maior ou igual >=
# res5 = (n1 >= n2)
# print (res5)
# #menor ou igual <=
# res6 = (n1 <= n2)
# print (res6)

#==================================================================================

# x = y = z = False
# n1 = n2 = 0

# print ("Digite um número:")
# n1 = int (input())
# print ("Digite outro número:")
# n2 = int (input())

# x = n1 == n2
# print ('São iguais? ', x, '\n')

# z = n1 > n2
# print (n1, 'é maior que', n2, '?', z, '\n')

# y = n1 != n2
# print ('São diferentes? '+ str(y) + '\n')

#==================================================================================

# x = y = 0
# n1 = n2 = 0
# print ("Digite um número:")
# n1 = int (input())
# print ("Digite outro número:")
# n2 = int (input())  
# x = n1 + n2
# print ('A soma é: ', x)

#================================================================================== 

# n= int (input("Digite um número que vai ser elevado a 5° potência: "))
# n5= n ** 5
# print (f'O número {n} elevado a 5° potência é: ', n5)


#==================================================================================

# nota1= int (input("Digite sua nota de 0 a 10: "))
# nota2= int (input("Digite sua segunda nota de 0 a 10: "))
# nota3= int (input("Digite sua terceira nota de 0 a 10: "))
# print (f'Suas notas são: ', nota1, nota2, nota3)
# media= (nota1 + nota2 + nota3) / 3
# print (f'Sua média é: {media:.2f}')
# if media >= 7:
#     print("Parabéns! Você foi aprovado!")
# else:
#     print("Tente novamente ano que vem!")   

#==================================================================================

#conversor de temperaturas
# celsius = float (input("Digite a temperatura em °C: "))
# fahrenheit = (celsius * 9/5) + 32
# print (f'A temperatura em Fahrenheit é: {fahrenheit:.2f} °F')
# kelvin = celsius + 273.15
# print (f'A temperatura em Kelvin é: {kelvin:.2f} K')


#==================================================================================

# #Área e perímetro de um retângulo
# largura = float (input("Digite a largura do retângulo: "))
# altura = float (input("Digite a altura do retângulo: "))
# area = largura * altura
# perimetro = 2 * (largura + altura)
# print (f'A área do retângulo é: {area:.2f}')
# print (f'O perímetro do retângulo é: {perimetro:.2f}')


#==================================================================================


# def regras_acesso_evento(idade, idade_acompanhante, acompanhante_presente):
#     if idade >= 18:
#         return "Acesso permitido."
#     elif idade_acompanhante >= 18 and acompanhante_presente:
#         return "Acesso permitido com acompanhante."
#     else:
#         return "Acesso negado."
    

# print ("bem vindo ao sistema de controle de acesso ao evento.")
# while True:
#     try:
#         idade = int (input("Digite sua idade: "))
#         if idade >= 0:
#             break
#         else:
#             print("Idade inválida. Por favor, digite uma idade válida.")
#     except ValueError:
#         print("Entrada inválida. Por favor, digite um número inteiro para a idade.")


# if idade < 12:
#     print("Acesso negado. Idade mínima de 12 anos é obrigatória.")
#     exit()


# acompanhante_presente = input("Você está acompanhado? (s/n): ").lower() == 's'
# idade_acompanhante = 0

# if acompanhante_presente:
#     while True:
#         try:
#             idade_acompanhante = int (input("Digite a idade do acompanhante: "))
#             if idade_acompanhante >= 0:
#                 break
#             else:
#                 print("Idade inválida. Por favor, digite uma idade válida.")
#         except ValueError:
#             print("Entrada inválida. Por favor, digite um número inteiro para a idade do acompanhante.")

# resultado = regras_acesso_evento(idade, idade_acompanhante, acompanhante_presente)
# print (resultado)

#==================================================================================

# tabela_de_notas = [ 
#     ['Ana', 8.5, 9.0],   
#     ['Bruno', 7.0, 6.5],  
#     ['Carla', 9.5, 10.0]  
# ] 


# nota_bruno = tabela_de_notas[1][2] 
# print(f"A segunda nota de {tabela_de_notas [1][0]} foi: {nota_bruno}") 


# nota_ana = tabela_de_notas[0][1]
# print(f"A primeira nota de {tabela_de_notas [0][0]} foi: {nota_ana}") 


# nota_carla = tabela_de_notas[2][1]
# print(f"A primeira nota da {tabela_de_notas [2][0]} foi: {nota_carla}") 
# print("\nAlunos na turma:") 
# for aluno in tabela_de_notas: 
#     print(f"- {aluno[0]}")
    
# print (f"\nTabela de notas completa:")
# for aluno in tabela_de_notas:
#     print(f"{aluno[0]}: Nota 1 = {aluno[1]}, Nota 2 = {aluno[2]}") 

#==================================================================================

# numeros_pares = [] # Começamos com uma lista vazia 
# numeros_impares = []

# print("Digite 5 números e eu separarei os impares dos pares.") 
# for i in range(5): 
#     numero = int(input(f"Digite o {i+1}º número: ")) 
#     if numero % 2 == 0:
#         numeros_pares.append(numero) 
#     else:
#         numeros_impares.append(numero)


# print(f"\nOs números pares que você digitou foram: {numeros_pares}")
# print(f"Os números ímpares que você digitou foram: {numeros_impares}")
#==================================================================================

# def mensagem_prog2():
#     print('mensagem programa 2, Hello Python!')

# if __name__ == '__main__':
#     mensagem_prog2()
# from prog1 import mensagem_prog1
#==================================================================================

# x = 50

# def func1():
#     x = 10
#     print("sou a função 1")
#     print (x)
    
# def func2():
#     x = 20
#     print("sou a função 2")
    
# def func3():
#     x = 30
#     print("sou a função 3")
    
    
# def main():
#     global x
#     print("sou a função principal")
    
#     func1()
#     func2()
#     func3()
    
#     print (x)
    
# if __name__ == '__main__':
#     main()

#==================================================================================

