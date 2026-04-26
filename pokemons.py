import requests  

ids_pokemons = [1, 4, 7, 25, 150, 15] 

for id in ids_pokemons: 
    url = f"https://pokeapi.co/api/v2/pokemon/{id}" 
    dadosIDS = requests.get(url)
    pokemon = dadosIDS.json()

    print(f"NOME: {pokemon['name']}")
    print(f"ALTURA: {pokemon['height']}")
    print(f"PESO: {pokemon['weight']}")
    print('---')