#Importa as bibliotecas internas para a animação de caractere
import sys
import time

#Cria uma função que realizará a animação de caractere
def animacao (texto, tempo = 0.05):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(tempo)

#Variável que guardará a escolha do usuário
opcao =- 1

#Enquanto o usuário não digitar a opção de saída, o menu se repetirá
while opcao != 2:

    #Menu
    try:
        print("\033[1mMenu de Serviço:\033[0m")
        print("\033[1m1\033[0m - Avaliar o SAC")
        print("\033[1m2\033[0m - Sair do menu")
        opcao = int(input("Informe uma opção: "))
    except ValueError:
        mensagem = "\033[1mInforme uma opção válida ⚠️\033[0m"
        animacao(mensagem)
        print('\n')
        continue

        #Ao digitar a opção de entrada, o menu se abre
    if opcao== 1:
        print('\n')
        while True:
            nota_input = input("De 0 a 100, como você avalia o nosso SAC?: ")
            try:
                nota = int(nota_input)
            except ValueError:
                print("\033[1mInforme uma nota válida ⚠️\033[0m")
                continue

            if nota_input.strip() == '-0':
                print("\033[1mInforme uma nota válida ⚠️\033[0m")
                continue

            if nota_input.strip() == '-100':
                print("\033[1mInforme uma nota válida ⚠️\033[0m")
                continue

            else:
                if nota < 0 and nota > 100:
                    print("\033[1mInforme uma nota válida ⚠️\033[0m")

                elif nota >= 90 and nota <= 100:
                    print("Atendimento avaliado como de qualidade 😀")
                    print("Muito obrigado pela avaliação!")
                    break

                elif nota >= 70 and nota <= 89:
                    print("Atendimento avaliado como neutro 😐")
                    print("Muito obrigado pela avaliação!")
                    break

                elif nota >= 0 and nota <= 69:
                    print("Atendimento avaliado como insastifatório ☹️")
                    print("Muito obrigado pela avaliação!")
                    break
        break

        #Ao digitar a opção de saída, o menu se fecha
    if opcao == 2:
        mensagem = "\033[1mSaindo do menu... 👋\033[0m"
        animacao(mensagem)
        break
    #Informa um erro de digitação
    else:
        mensagem = "\033[1mInforme uma opção válida ⚠️\033[0m"
        animacao(mensagem)
        print('\n')