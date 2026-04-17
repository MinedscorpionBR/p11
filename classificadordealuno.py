nota = float(input("Classificador de aluno: "))

if nota >= 9:
    print("Conceito A, aluno perfeito")
elif nota >= 7:
    print("Conceito B, aluno prestativo")
elif nota >= 5:
    print("Conceito C, aluno vagabundo")
else:
    print("Conceito D, o que você ainda faz na escola")
