#Comparando DNA's de bactérias com o DNA de humanos!

arquivoPrincipal = open("16s_bacteria.fasta").read()
arquivoSecundario = open("bacteria.html", "w")
contador = {} #Dicionário que será utilizado para contagem!

for z in ['A','T','C','G']:
    for j in ['A','T','C','G']:
        contador[z+j] = 0


arquivoPrincipal = arquivoPrincipal.replace('\n', "")

for t in range(len(arquivoPrincipal) - 1):
    contador[arquivoPrincipal[t] + arquivoPrincipal[t + 1]] += 1

print(contador)

#Criando arquivo HTML!

arquivoSecundario.write("<div>")
contagem = 1

for r in contador:
    t = contador[r]/max(contador.values())
    arquivoSecundario.write("<div style='width:100px; border:1px solid #111; height: 100px; float:left; background-color: rgba(0,0,255, " + str(t) +"')>" + r + "</div>")
    if contagem % 4 == 0:
        arquivoSecundario.write("<div style='clear:both'></div>")
    contagem += 1
arquivoSecundario.close()