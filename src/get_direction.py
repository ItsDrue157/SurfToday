def calcularDirecaoDoVento(direcaoDoVento):
    
    if direcaoDoVento >= 337.5 or direcaoDoVento <= 22.5:
        return(f'A direcao do vento da onda é para Norte')

    #Nordeste
    elif direcaoDoVento >= 22.5 and direcaoDoVento <67.5:
        return(f'A direcao do vento da onda é para Nordeste')

    #Leste
    elif direcaoDoVento >= 67.5 and direcaoDoVento < 112.5:
        return(f'A direcao do vento da onda é para Leste')

    #Sudeste
    elif direcaoDoVento >= 112.5 and direcaoDoVento <157.5:
        return(f'A direcao do vento da onda é para Sudeste')

    #Sul
    elif direcaoDoVento >= 157.5 and direcaoDoVento < 202.5:
        return(f'A direcao do vento da onda é para Sul')

    #Sudoeste
    elif direcaoDoVento >= 202.5 and direcaoDoVento < 247.5:
        return(f'A direcao do vento da onda é para Sudoeste')

    #Oeste
    elif direcaoDoVento >= 247.5 and direcaoDoVento < 292.5:
        return(f'A direcao do vento da onda é para Oeste')

    #Noroeste
    elif direcaoDoVento >= 292.5 and direcaoDoVento < 337.5:
        return(f'A direcao do vento da onda é para Noroeste')
    


def calcularVentoTerral(ventoAtual):
    if ventoAtual >= 300 and ventoAtual <= 330:
        return ('A praia ta perfeita pro swell brother ')
