#IMPORTANDO AS BIBLIOTECAS NECESSÁRIAS 
import requests  # Para acessar dados da internet (API)
import openpyxl  # Para criar e editar arquivos do Excel (.xlsx) 

#CRIANDO UM NOVO ARQUIVO NO EXCEL 
dadosXLSX = openpyxl.Workbook() 

#CRIA UMA ABA DA PLANILHA COM O NOME PERSONAGEM 
dadosXLSX.create_sheet ('PERSONAGEM') 
 
#SELECIONA A ABA PERSONAGEM PARA COLOCAR DADOS 
planilha = dadosXLSX ['PERSONAGEM'] 

#ADICIONA UM CABEÇALHO NA PLANILHA NA PRIMEIRA LINHA DO EXCEL
planilha.append(['ID', 'NOME', 'STATUS', 'ESPÉCIE', 'ORIGEM', 'IMAGEM']) 

#BUSCA O PERSONAGEM
url_1 = "https://rickandmortyapi.com/api/character/167" 
url_2 = "https://rickandmortyapi.com/api/character/200" 
url_3 = "https://rickandmortyapi.com/api/character/1"

resposta = requests.get(url_1) 

if resposta.status_code == 200: 
    personagem = resposta.json() 

    dados1 = [ 
        personagem['id'],
        personagem['name'], 
        personagem['status'], 
        personagem['species'], 
        personagem['origin']['name'], 
        personagem['image'],
        
    ] 
    #COLOCA A LINHA NA PLANILHA     
    planilha.append(dados1) 


    resposta = requests.get(url_2) 

if resposta.status_code == 200: 
    personagem = resposta.json() 

    dados2 = [ 
        personagem['id'],
        personagem['name'], 
        personagem['status'], 
        personagem['species'], 
        personagem['origin']['name'], 
        personagem['image'], 
        
    ] 
    #COLOCA A LINHA NA PLANILHA     
    planilha.append(dados2) 

    resposta = requests.get(url_3) 

if resposta.status_code == 200: 
    personagem = resposta.json() 

    dados3 = [ 
        personagem['id'],
        personagem['name'], 
        personagem['status'], 
        personagem['species'], 
        personagem['origin']['name'], 
        personagem['image']
        
    ] 
    #COLOCA A LINHA NA PLANILHA     
    planilha.append(dados3) 

dadosXLSX.save('PERSONAGEM_RICK&MORTY.xlsx')





          
