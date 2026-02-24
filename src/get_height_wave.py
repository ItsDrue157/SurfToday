def calcularAlturaDaOnda(alturaDaOnda):
    
    if alturaDaOnda <= 1:
        return alturaDaOnda * 100
    
    elif alturaDaOnda >= 1:
        return alturaDaOnda 
    else:
        return 'mar ta negativo menor'