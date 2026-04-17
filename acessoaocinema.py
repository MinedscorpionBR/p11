idade = int(input("Digite sua idade: "))
cupom = input("Voce tem carteirinha de estudante? (s/n): ")

if idade < 101 and cupom  == "s":
    print("Voce pode entrar na seção")
elif idade < 17 and cupom  == "n":
    print("Pode entrar, crianças não precisam de carteirinha")
else:
    print("Voce nao pode entrar, volta na entrada e compra um inteiro, otario")
