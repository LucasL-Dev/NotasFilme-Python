NotaFilme = int(input("Qual a nota do Filme?"))

if (NotaFilme >= 9) and (NotaFilme <= 10):
    print ("Excelente!")
elif (NotaFilme >= 7) and (NotaFilme <= 8):
    print ("Muito Bom")
elif (NotaFilme >= 5) and (NotaFilme <= 6):
    print ("Regular")
else:
    print ("Ruim")