#calculo de consumo de carbono.
#calcular veiculos e meios de consumo do carbono.
def lin ():
  print("---" * 65)


lin()
print('------------------ BEM VINDO A INTRANET DA SUA EMPRESA "MALEO" ------------------')
lin()
print("------------------ A SEGUIR RESPONDA ALGUMAS PERGUNTAS PARA QUE POSSAMOS CALCULAR A QUANTIDADE DE CARBONO PRODUZIDO PELA SUA EMPRESA ------------------")
lin()
carros = int(input("Quantos carros a sua frota atual possui ? : "))
distanciaCarros = float(input("Qual a média de Km's rodados por cada carro ao dia ? : "))
caminhoes = int(input("Quantos caminhões a sua frota atual possui ? : "))
distanciaCaminhoes = int(input("Qual a média de Km's rodados por cada caminhão ao dia ? : "))
energia = int(input("Quantos Kwh de energia a sua empresa gasta ao mês? : "))

co2Carros = carros * (distanciaCarros * 2.28)
co2Caminhoes = caminhoes * (distanciaCaminhoes * 4)
co2Energia = energia * 0.09
co2Total = co2Caminhoes + co2Carros + co2Energia

lin()
print(f'A quantidade total de CO2 produzido pela sua empresa na data atual é {co2Total:.2f} (valor em kilos)')
lin()
print("------------------  INICIANDO APLICATIVO DE CONSUMO DE CARBONO... ------------------ ")
lin()
print("------------------ CARREGANDO ------------------")
print("------------------ CARREGANDO ------------------")
lin()
print('------------------ BEM VINDO AO APLICATIVO DE CONSUMO DE CARBONO ----------------------------------')
print(' Tipos de ação a ser selecionada: ')
print(' Compra & Venda de créditos de CO2.')
lin()
consumo = float(input('Entre com a quantidade de carbono produzido [CO2] (valor por tonelada): '))
lin()
if consumo >= 500 :
  conhecer = input("Você esta produzindo muito carbono, gostaria de conhecer sobre a Iniciativa Carbono Neutro ? [S/N] ")
  lin()
  if (conhecer == "S" or conhecer == "s"):
      print("----------- BEM VINDO A INICIATIVA CARBONO NEUTRO ---------- ")
      lin()
      print("A iniciativa carbono neutro consiste em monitorar e calcular as emissões dos gases causadores do efeito estufa, \n e o Carbono que sua empresa produz atualmente esta prejudicando o meio ambiente, pois o CO2 não pode ser extinto, \n mas pode ser compensado com a compra de Créditos de CO2 \n A compra e venda de créditos consiste basicamente em investir em meios alternativos de conservação. \n A onde todo o dinheiro arrecadado é convertido e direcionado a praticas mais sustentaveis de produção.")
      lin()
      print("----------- A seguir sera ofertado ao senhor a quantidade de créditos a serem comprados -----------")
      print("----------- VALOR DE COMPRA: R$365,00 POR TONELADA ----------- ")
      calculo = int(input("Quantos créditos você gostaria de comprar ? : "))
      lin()
      calculoReal = calculo * 365
      print(f'---------- O valor final da sua compra de créditos de carbono é R${calculoReal:.2f}')
      print("---------- Os créditos serão compensados em até 24h após o pagamento e estará disponivel em seu banco de investimentos.")
      print("---------- Muito obrigado por colaborar com o Meio Ambiente.")
      lin()

  else:
      print("Ok, muito obrigado por usar nossa aplicação")
else:
  investir = input("Atualmente sua empresa não produz muitos GEF, mas você ainda pode investir em meios de conservação, gostaria de confirmar se possui créditos para venda ? [S/N] ")
  if (investir == "S" or investir == "s") :
     print("----------- EM ANÁLISE... ----------- ")
     print("----------- EM ANÁLISE... ----------- ")
     print("----------- EM ANÁLISE... ----------- ")
     print("----------- EM ANÁLISE... ----------- ")
     lin()
     creditos = input("----------- VOCÊ NÃO POSSUI CRÉDITOS, GOSTARIA DE COMPRAR ? [S/N] ----------- ")
     lin()
     if (creditos == "S" or creditos == "s") :
      print("----------- VALOR DE COMPRA: R$365,00 POR TONELADA ----------- ")
      calculo2 = int(input("Quantos créditos você gostaria de comprar para sua empresa ?: "))
      calculoReal2 = calculo2 * 365
      print(f'---------- O valor final da sua compra de créditos de carbono é R${calculoReal2:.2f}')
      print("---------- Os créditos serão compensados em até 24h após o pagamento e estará disponivel em seu banco de investimentos.")
      print("---------- Muito obrigado por colaborar com o Meio Ambiente.")
      lin()
     else:
        print("Ok, muito obrigado por usar nossa aplicação")
  else:
    print("Ok, muito obrigado por usar nossa aplicação")







