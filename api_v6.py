import requests  

cep = '06760-100'
url = f"https://viacep.com.br/ws/{cep}/json/"  

# Faz a requisição
dadosVIACEP = requests.get(url)

# Mostra a resposta inteira
print(dadosVIACEP.json())

# Mostra campos corretos que existem na resposta
print(f"CEP: {dadosVIACEP.json()['cep']}")
print(f"LOGRADOURO: {dadosVIACEP.json()['logradouro']}")
print(f"BAIRRO: {dadosVIACEP.json()['bairro']}")
print(f"CIDADE: {dadosVIACEP.json()['localidade']}")
print(f"UF: {dadosVIACEP.json()['uf']}")