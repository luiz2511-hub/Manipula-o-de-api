import requests

# Lista de CEPs
ceps = ['01001000', '30140071', '04004000']

# Para cada CEP na lista
for cep in ceps:
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        print(f"CEP: {dados.get('cep')}")
        print(f"Logradouro: {dados.get('logradouro')}")
        print(f"Bairro: {dados.get('bairro')}")
        print(f"Cidade: {dados.get('localidade')}")
        print(f"Estado: {dados.get('uf')}")
        print('---')
    else:
        print(f"Erro ao buscar o CEP {cep}")
