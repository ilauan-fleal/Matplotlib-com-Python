import matplotlib.pyplot as plt
import random

#No BoxPlot, a visualização de dados é representada, por intermédio de quarti.

#Em que, o retângulo principal, concentra cerca de 50% desses dados.

#Cria-se uma lista vazia!

lista = []

for z in range(100):
    n = random.randint(0,1000)
    lista.append(n)

plt.boxplot(lista) #Gerando o BoxPlot
plt.title("Estrutura de BoxPlot:") #Definindo um título
plt.show() #Exibe o BoxPlot











