import requests 
import json 

ids_personagens = [ 1, 2, 3, 4, 5, 10, 15, 21, 25, 35,
    38, 42, 45, 53, 69, 70, 95, 108, 118, 127,
    138, 143, 157, 167, 175, 200, 239, 250, 265
 ] 


for ids in ids_personagens: 
    url = f"https://rickandmortyapi.com/api/character/{ids}"
    print(url) 

    dadosIDS = requests.get(url) 
    print(dadosIDS.json())


