praias = {
    "arpoador": {
        "lat": -22.990,
        "lon": -43.191,
        "orientacao": 160,  # A praia olha para o Sudeste
    },
    "barra_da_tijuca": {
        "lat": -23.012,
        "lon": -43.324,
        "orientacao": 185,  # A praia olha quase direto para o Sul
    }
}


def calcularVentoDaPraia(ventoApi, ):
    margem = 15
    ventoTerral = (praias['orientacao'] - 180) % 360
    
    limiteMinimo = (ventoTerral - margem) % 360
    limiteMaximo = (ventoTerral + margem) % 360 
    


    if limiteMinimo < limiteMaximo:
        if ventoApi >= limiteMinimo and ventoApi <= limiteMaximo:
            return 'Vento Terral'
        

    elif limiteMinimo > limiteMaximo:
        if ventoApi >= limiteMinimo or ventoApi <= limiteMaximo:
            return 'Vento terral '


