import random
import time



print("=================================")
print("   🎰 BEM-VINDO AO CASSINO 🎰")
print("=================================")


nome = input("\n Digite seu nome: ")

saldo = float(input("Digite seu saldo inicial: R$ "))

pagamento = input("Qual a forma de pagamneto: (Boleto/Cartão/Pix): ")

print(f"\nBem vindo ao cassino, {nome}!")
print(f"Esse é seu saldo disponivel: R${saldo:.2f}")

historico = []

while True: 

    print("\n=================================")
    print("            MENU")
    print("=================================")
    print("1 - Caça Níquel")
    print("2 - Roleta")
    print("3 - Blackjack")
    print("4 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\n🎰 Você escolheu o Caça Níquel!")

        aposta = float(input("Digite o valor da aposta: R$ "))

        if aposta > saldo:
            print("❌ Saldo insuficiente!")

        else:

            simbolos = ["🍒", "💎", "7️⃣", "⭐"]

            print("\nGirando...")
            time.sleep(2)

            resultado1 = random.choice(simbolos)
            resultado2 = random.choice(simbolos)
            resultado3 = random.choice(simbolos)

            print(f"\n {resultado1} | {resultado2} | {resultado3} |")

            if resultado1 == resultado2 == resultado3:

                premio = aposta * 2
                saldo += premio

                print("\n🎉 Parabéns!!! Você Ganhou!!!")
                print(f"💰 Você ganhou R${premio:.2f}")

            else:

                saldo -= aposta

                print("\n😢 Você perdeu!")
                print(f"💸 Você perdeu R${aposta:.2f}")

                print(f"\n💵 Saldo atual: R${saldo:.2f}")
    
    elif opcao == 2:
        print("\n🎡 Você escolheu a Roleta!")

        aposta = float(input("Digite o valor da aposta: R$ "))

        if aposta > saldo:
            print("❌ Saldo insuficiente!")

        else:

            numero_jogador = int(input("Escolha um número  de 0 a 10: "))

            print("\nGirando a roleta...")
            time.sleep(2)

            numero_roleta = random.randint(0, 10)

            print(f"\n🎡 Número sorteado: {numero_roleta}")

            if numero_jogador == numero_roleta:

                premio = aposta * 5 
                saldo += premio

                print("\n🎉 Parabéns!!! Você Ganhou!!!")
                print(f"💰 Você ganhou R${premio:.2f}")

            else:

                saldo -= aposta

                print("\n😢 Você Errou!!!")
                print(f"💸 Você perdeu R$ {aposta:.2f}")

                print(f"\n💵 Saldo atual: R$ {saldo:.2f}")
    
    elif opcao == 3:
        print("\n🃏 Você escolheu a Blackjack!")

        aposta = float(input("Digite o valor da aposta: R$ "))

        if aposta > saldo:
            print("❌ Saldo insuficiente!")

        else:
            print("\nDistribuindo as cartas...")
            time.sleep(2)

            jogador = random.randint(1,11) + random.randint(1,11)

            dealer = random.randint(1, 11) + random.randint(1,11)

            print(f"\n🃏 Sua pontuação: {jogador}")
            print(f"\n🎰 Pontuação do dealer: {dealer}")

        if jogador > 21:

            saldo -= aposta

            print("\n❌ Você estourou 21!")
            print(f"💸 Você perdeu R$ {aposta:.2f}")

        elif dealer > 21:

            premio = aposta * 2
            saldo += premio

            print("\n🎉 Dealer estourou!!!")
            print(f"💰 Você ganhou R$ {premio:.2f}")

        elif jogador > dealer:

            premio = aposta * 2
            saldo += premio

            print("\n🎉 Você ganhou!!!")
            print(f"💰 Você ganhou R$ {premio:.2f}")

        elif dealer > jogador:

            saldo -= aposta

            print("\n😢 Dealer venceu!!!")
            print(f"💸 Você perdeu R$ {aposta:.2f}")

        else:

            print("\n🤝 Empate!!!")

        print(f"\n💵 Saldo atual: R$ {saldo:.2f}")

    elif opcao == 4:
        print("\n Saindo do cassino...")
        break

    else:
        print("\n❌ Opção inválida!")


print("\n=================================")
print("      DADOS DO JOGADOR")
print("=================================")
print(f"Nome: {nome}")
print(f"Saldo final: R$ {saldo:.2f}")
print(f"Pagamento: {pagamento}")
print("=================================")
print("Obrigado por jogar no nosso cassino!")
   