def jogo01():
    print("(  {}  ) | ( {} ) | ( {} )".format(jogo[1],jogo[2],jogo[3]))
    print("------------------------")
    print("(  {}  ) | ( {} ) | ( {} )".format(jogo[4],jogo[5],jogo[6]))
    print("------------------------")
    print("(  {}  ) | ( {} ) | ( {} )".format(jogo[7],jogo[8],jogo[9]))
jogo={1:"1",2:"2",3:"3",4:"4",5:"5",6:"6",7:"7",8:"8",9:"9"}
cont0=0
posicoes=[]
while True:
    jogo01()
    cont0=cont0+1
    if cont0%2==1:
        while True:
            try:
                numX=int(input("Vez do jogador X. Escolha uma posição disponível"))
                if numX>9 or numX<1:
                    print("Número fora do tabuleiro. Tente novamente")
                    continue
                elif numX not in posicoes:
                    posicoes.append(numX)
                    jogo[numX]="X"
                    break
                else:
                    print("Essa posição já foi escolhida! Tente novamente")
                    continue
            except (ValueError):
                print("Digite um número válido!")
                continue
    elif cont0%2==0:
        while True:
            try:
                numO=int(input("Vez do jogador O. Escolha uma posição disponível"))
                if numO>9 or numO<1:
                    print("Número fora do tabuleiro. Tente novamente")
                    continue
                elif numO not in posicoes:
                    posicoes.append(numO)
                    jogo[numO]="O"
                    break
                else:
                    print("Essa posição já foi escolhida! Tente novamente")
                    continue
            except (ValueError):
                print("Digite um número válido")
                continue
    if jogo[1]==jogo[2] and jogo[2]==jogo[3]:
        jogo01()
        if jogo[1]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[1]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[4]==jogo[5] and jogo[5]==jogo[6]:
        jogo01()
        if jogo[4]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[4]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[7]==jogo[8] and jogo[8]==jogo[9]:
        jogo01()
        if jogo[7]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[7]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[1]==jogo[4] and jogo[4]==jogo[7]:
        jogo01()
        if jogo[7]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[7]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[2]==jogo[5] and jogo[5]==jogo[8]:
        jogo01()
        if jogo[2]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[2]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[3]==jogo[6] and jogo[6]==jogo[9]:
        jogo01()
        if jogo[3]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[3]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[1]==jogo[5] and jogo[5]==jogo[9]:
        jogo01()
        if jogo[1]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[1]=="O":
            print("O jogador O venceu!!")
            break
    elif jogo[3]==jogo[5] and jogo[5]==jogo[7]:
        jogo01()
        if jogo[7]=="X":
            print("O jogador X venceu!!")
            break
        elif jogo[7]=="O":
            print("O jogador O venceu!!")
            break
    elif len(posicoes)==9:
        jogo01()
        print("O jogo acabou empatado")
        break
    