somaMaximas = 0
mesesEscaldantes = 0
maior = 0
menor = 0
maisQuente = 0
menosQuente = 0

for i in range(1,13):
    #Leitura mês
    mes = int(input("Informe o mês (de 1 a 12): "))
    #Validação mês
    if mes < 1 or mes > 12:
        print("Erro. O mês deve estar dentro do intervalo [1,12].")
        mes = int(input("Informe o mês (de 1 a 12): "))
    
    #Leitura da temperatura máxima
    tempMax = float(input("Informe a temperatura máxima do mês em Celsius: "))
    #Validação da temperatura máxima
    if tempMax < -60 or tempMax > 50:
        print("Erro. A temperatura deve estar dentro do intervalo. [-60,50].")
        tempMax = float(input("Informe a temperatura máxima do mês em Celsius: "))
    
    #Soma das temperaturas máximas
    somaMaximas += tempMax

    #Contagem da quantidade de meses escaldantes
    if tempMax > 33:
        mesesEscaldantes += 1

    #Mês mais escaldante
    if maior == 0:
        maior = tempMax
        maisQuente = mes
    else:
        if tempMax > maior:
            maior = tempMax
            maisQuente = mes
    
    #Mês menos escaldante
    if menor == 0:
        menor = tempMax
        menosQuente = mes
    else:
        if tempMax < menor:
            menor = tempMax
            menosQuente = mes
    
#Calculo da temperatura média máxima anual
mediaMaxAnual = somaMaximas / 12

#Conversão dos meses mais e menos escaldantes para extenso
meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
maisExtenso = ""
menosExtenso = ""

for i in range(0,12):
    if maisQuente - 1 == i:
        maisExtenso = meses[i]

    if menosQuente - 1 == i:
        menosExtenso = meses[i]


print(f"Temperatura média máxima anual: {mediaMaxAnual:.2f}")
print(f"Quantidade de meses escaldantes: {mesesEscaldantes}")
print(f"Mês mais escaldante do ano: {maisExtenso}")
print(f"Mês menos escaldante do ano: {menosExtenso}")