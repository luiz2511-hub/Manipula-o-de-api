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
url = "https://rickandmortyapi.com/api/character/167" 
resposta = requests.get(url) 

if resposta.status_code == 200: 
    personagem = resposta.json() 

    dados = [ 
        personagem['id'],
        personagem['name'], 
        personagem['status'], 
        personagem['species'], 
        personagem['origin']['name'], 
        personagem['image']
    ] 
    #COLOCA A LINHA NA PLANILHA     
    planilha.append(dados) 

dadosXLSX.save('PERSONAGEM_RICK&MORTY.xlsx')