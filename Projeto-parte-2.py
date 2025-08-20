import matplotlib.pyplot as plt

# Carga dos dados 
def cargaDados(nomeArquivo):
    with open(nomeArquivo) as arquivo:
        dados = []
        for linha in arquivo:
            aux = linha[:-1].split(",")
            dados.append(aux)
    return dados
    
# Exclusão do cabeçalho
def listaSemCabecalho(lista):
    novaLista = []
    i = 1
    while i < len(lista):
        novaLista.append(lista[i])
        i += 1
    return novaLista

# Visualização usuário 
def visualizacaoUsuario(lista,dataInicial,dataFinal,selecaoDados):
    dentro_intervalo = False
    cabecalho = ["Data","Precipitação","Temperatura máxima","Temperatura mínima","Horas de insolação","Temperatura média","Umidade relativa"," Velocidade vento"]
    if selecaoDados == 1:
        print(f"{cabecalho[0]} | {cabecalho[1]} | {cabecalho[2]} | {cabecalho[3]} | {cabecalho[4]} | {cabecalho[5]} | {cabecalho[6]} | {cabecalho[7]}")
    elif selecaoDados == 2: 
        print(f" {cabecalho[1]}")
    elif selecaoDados == 3:
        print(f"{cabecalho[2]} | {cabecalho[3]} | {cabecalho[4]} | {cabecalho[5]}")
    else:
        print(f"{cabecalho[6]} | {cabecalho[7]}")

    for item in lista:
        if item[0][3:] == dataInicial:
            dentro_intervalo = True
        if item[0][3:] == dataFinal:
            dentro_intervalo = False
        if dentro_intervalo == True or item[0][3:] == dataFinal:
            if selecaoDados == 1:
                print(f"{item[0]} | {item[1]} | {item[2]} | {item[3]} | {item[4]} | {item[5]} | {item[6]} | {item[7]}")
            elif selecaoDados == 2:
                print(f"{item[1]}")
            elif selecaoDados == 3:
                print(f"{item[2]} | {item[3]} | {item[4]} | {item[5]}")
            else: 
                print(f"{item[6]} | {item[7]}")

# Dicionário de precipitação e comparação
def precipitacao (dados):
    dicPrecipitacao = {}

    maiorPrecip = 0
    mesAnoMaiorPrecip = ""
    
    for linha in dados:
        key = linha[0][3:]
        if key not in dicPrecipitacao:
            dicPrecipitacao[key] = 0
        
        dicPrecipitacao[key] += float(linha[1])

        if dicPrecipitacao[key] > maiorPrecip:
            maiorPrecip = dicPrecipitacao[key]
            mesAnoMaiorPrecip = key

    print(f"Maior precipitação: {maiorPrecip}")
    print(f"Mês/ano da maior precipitação: {mesAnoMaiorPrecip}")

    return dicPrecipitacao
    
# Média das temperaturas mínimas de determinado mês nos últimos 11 anos (2006 a 2016)
def tempMediaMinMes (lista, mes):
    dicTempMin = {}
    dicQtdDias = {}
    anoInicio = "2006"
    anoFim = "2016"
    intervalo = False
    for linha in lista:
        key = linha[0][3:]
        if linha[0][6:] == anoInicio:
            intervalo = True
        if linha[0][6:] == anoFim:
            intervalo = False
        if intervalo == True or linha[0][6:] == anoFim:
            if linha[0][3:5] == mes:
                if key not in dicTempMin:
                    dicTempMin[key] = 0  
                    dicQtdDias[key] = 0        
                dicTempMin[key] += float(linha[3])
                dicQtdDias[key] += 1

    for key in dicTempMin:
        dicTempMin[key] = dicTempMin[key] / dicQtdDias[key]
        print(f"{key}: {dicTempMin[key]:.2f}")
    
    return dicTempMin

# Geração do gráfico
def geraGrafico(dicionario):
    mesAno = dicionario.keys()
    mediaTempMin = dicionario.values()
    plt.bar(mesAno,mediaTempMin, color="blue")
    plt.title("Média de temperatura mínima do mês nos últimos 11 anos.")
    plt.xlabel("Mês/ano", color="blue")
    plt.ylabel("Média das temperaturas mínimas", color="blue")
    plt.show()

#Caluclo média geral da temperatura mínima do mês escolhido nos últimos 11 anos(2006 a 2016)
def mediaGeralTempMinMes (dicionario):
    soma = 0
    cont = 0
    for key in dicionario:
        soma += dicionario[key]
        cont += 1
    media = soma / cont
    #print(f"Média geral da temperatura mínima do mês{key[0:2]} de 2006 a 2016: {media:.2f}")
    return media


dadosBrutos = cargaDados("Anexo_Arquivo_Dados_Projeto_Logica_e_programacao_de_computadores.csv")
dados = listaSemCabecalho(dadosBrutos)

# Entrada de dados para visualização do usuário
print("Informe o período em que deseja vizualizar os dados: ") 
validacaoMes = ["01","02","03","04","05","06","07","08","09","10","11","12"]

mesInicio = input("Mês inicial (de 01 a 12): ")
while mesInicio not in validacaoMes: #Validação do mês
    mesInicio = input("Mês inicial (Obs: o mês deve ter dois digitos, sendo de 01 a 12): ")

anoInicio = input("Ano inicial (de 1961 a 2016): ")
while int(anoInicio) < 1961 or int(anoInicio) > 2016: # Validação do ano
    anoInicio = input("Ano inicial (de 1961 a 2016): ")

mesFim = input("Mês final (de 01 a 12): ")
while mesFim not in validacaoMes: #Validação do mês
    mesFim = input("Mês final (Obs: o mês deve ter dois digitos, sendo de 01 a 12): ")

anoFim = input("Ano final (de 1961 a 2016): ")
while int(anoFim) < 1961 or int(anoFim) > 2016 or int(anoFim) < int(anoInicio): # Validação do ano
    anoFim = input("Ano final (de 1961 a 2016): ")

dataInicial = mesInicio + "/" + anoInicio
dataFinal = mesFim + "/" + anoFim

print("Informe a seleção de dados para o período desejado: ")
selecaoDados = int(input("Para visualizar todos os dados digite: 1 \nPara visualizar apenas dados de precipitação digite: 2 \nPara visualizar apenas dados de temperatura digite: 3\nPara visualizar apenas dados de umidade e vento digite 4: \n"))
while selecaoDados < 1 or selecaoDados > 4:
    selecaoDados = int(input("Para visualizar todos os dados digite: 1 \nPara visualizar apenas dados de precipitação digite: 2 \nPara visualizar apenas dados de temperatura digite: 3\nPara visualizar apenas dados de umidade e vento digite 4: \n"))

#Visualização dos dados solicitados pelo usuário
visualizacaoUsuario(dados,dataInicial,dataFinal,selecaoDados)

# Mês/ano com maior precipitação
precipitacao(dados)

# Entrada de dados para calculo da média da temperatura mínima de um determinado mês nos últimos 11 anos (2006 a 2016)
print("Para consultar a média da temperatura mínima de determinado mês nos últimos 11 anos (2006 a 2016): ")
mes = input("Informe o mês (de 01 a 12): ")
while mes not in validacaoMes:
    mes = input("Informe o mês (Obs: o mês deve ter dois digitos, sendo de 01 a 12): ")

# Média da temperatura mínima de um determinado mês nos últimos 11 anos (2006 a 2016)
dicionarioTempMinMes = tempMediaMinMes(dados,mes)

# Gráfico da média da temperatura de um determinado mês nos últimos 11 anos (2006 a 2016)
geraGrafico(dicionarioTempMinMes)

# Média geral da temperatura mínima do mês escolhido nos últimos 11 anos(2006 a 2016)
media = mediaGeralTempMinMes(dicionarioTempMinMes)
print(f"Média geral da temperatura mínima do referido mês nos últimos 11 anos (2006 a 2016): {media:.2f} °C")