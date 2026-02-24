import requests
from get_direction import calcularDirecaoDoVento, calcularVentoTerral
from get_height_wave import calcularAlturaDaOnda
from directions_beaches import praias

urlApi = f'https://marine-api.open-meteo.com/v1/marine?latitude=54.544587&longitude=10.227487&current=wave_height,wave_direction,wind_wave_period,wind_wave_height,wind_wave_direction&timezone=America%2FSao_Paulo&forecast_days=1'
urlApiVentoDirection = 'https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current=wind_direction_10m'
response = requests.get(urlApi)

dados = response.json()


ventoTerral = dados['current']
direcaoDoVento = dados['current']['wave_direction']
alturaDaOnda = dados['current']['wave_height']


print(f'Hoje tá na marola, ondas com: {int(calcularAlturaDaOnda(alturaDaOnda))} cm ')
print(calcularDirecaoDoVento(direcaoDoVento))




#print(dados)