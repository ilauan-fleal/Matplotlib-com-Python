#Construindo legendas , para os gráficos!
import matplotlib.pyplot as plt

#Definindo os parâmetros, para o primeiro gráfico!

x1 = [1, 2, 3, 4, 5, 7, 8, 9, 10]

y1 = [3, 2, 5, 4, 6, 7, 8, 9, 11]

#Definindo os parâmetros, para o segundo gráfico!

x2 = [2, 3, 4, 5, 6, 7, 8, 9, 10]

y2 = [2, 5, 8, 10, 6, 7, 8, 9, 10]


plt.title("Gráficos de barras, comparados um com o outro!")

plt.xlabel("Eixo x")

plt.ylabel("Eixo y")


plt.bar(x1, y1, label = "Gráfico azulado")

plt.bar(x2, y2, label = "Gráfico laranja")

plt.legend()
plt.show()
