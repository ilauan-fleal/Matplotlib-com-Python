import matplotlib.pyplot as plt

#Usando a matplotlib, para construir um gráfico de barras!!

x = [1, 7, 9 , 10, 12]

y = [2, 14, 18, 20, 24]

titulo = "Gráfico em formato de barras"

eixoX = "X"

eixoY = "Y"

plt.title(titulo)

plt.xlabel(eixoX)

plt.ylabel(eixoY)


#Formato de barra!
plt.bar(x,y)


#Exibe o gráfico!
plt.show()






