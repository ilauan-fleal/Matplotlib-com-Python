#Agora, utilizando um dos parâmetros do código anterior, produzir um gráfico de dispersão + gráfico de linhas!
import matplotlib.pyplot as plt



x1 = [1, 2, 3, 4, 5, 7, 8, 9, 10]

y1 = [3, 2, 5, 4, 6, 7, 8, 9, 11]



plt.title("Gráficos de barras, comparados um com o outro!")

plt.xlabel("Eixo x")

plt.ylabel("Eixo y")


plt.scatter(x1,y1, label = "Pontos recebidos", color = "blue", marker = ".", s=200) #Produz gráfico com vários pontos, que estão dispersos!
plt.plot(x1,y1, label = "Pontos ligados", color = "black", marker = "_", linestyle=":")    #Plotam-se as linhas, que vão ligar os pontos!



plt.legend()
plt.show()



