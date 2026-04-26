import requests  
import openpyxl 

dadosXLSX = openpyxl.Workbook() 

#CRIA UMA ABA NA PLANILA
dadosXLSX.create_sheet('aliens') 
#SELECIONA A ABA CRIADA E COLOCA DADOS
planilha = dadosXLSX['aliens'] 

planilha.append(['ID','NOME', 'STATUS', 'ESPÉCIE'])



url = "https://rickandmortyapi.com/api/character/" 


# Parâmetros para buscar apenas personagens da espécie "Alien"  
params = {
    'status' : 'alive' 
    
} 


# FAZ O PEDIDO PARA API PARA USAR ESSES PARAMETROS
resposta = requests.get(url, params = params) 





# Verifica se a requisição foi bem-sucedida 
if resposta.status_code == 200: 
    dados = resposta.json() 

    # 'results' contém a lista de personagens encontrados
    personagens = dados['results'] 

    for personagem in personagens: 
        dados_personagem = [ 
            personagem['id'], 
            personagem['name'], 
            personagem['status'], 
            personagem['species'] 
        ] 
        planilha.append(dados_personagem) 


dadosXLSX.save("ALIENS_RICK_MORTY.xlsx")        



        
        

