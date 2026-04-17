Velocidade = int(input("Sistema para medir velocidade! Digite Digite a velocidade do carro (km/h): "))

if Velocidade >= 0 and Velocidade <= 80 :
    print("Velocidade ok, mas eu quero um pix")
elif Velocidade >= 81 and Velocidade <= 100 :
    print("MULTADO, FAZ O PIX")
elif Velocidade >= 161 and Velocidade <= 200 :
    print("VOCÊ QUER NOS MATAR?")
else:
    print("socorro Deus...")
