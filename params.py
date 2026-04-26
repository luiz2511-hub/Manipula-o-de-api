import requests 

url = "https://api.genderize.io" 

params = { 
    'name':'luiz'
}

resposta = requests.get(url, params=params) 

print(resposta.json())