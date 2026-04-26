import requests 
import openpyxl 

dadosXLSX = openpyxl.Workbook() 

#CRIANDO UMA ABA NA PLANILHA 
dadosXLSX.create_sheet('GATO') 

#SELECIONA A ABA PERSONAGEM PARA COLOCAR DADOS 
planilha = dadosXLSX ['GATO'] 

planilha.append(['ID', 'URL', 'WIDTH', 'HEIGHT']) 

url = "https://api.thecatapi.com/v1/images/search" 
resposta = requests.get(url) 

if resposta.status_code == 200: 
    gato = resposta.json()[0] 

    dados = [ 
        gato['id'],
        gato['url'], 
        gato['width'], 
        gato['height']
    ] 
    #COLOCA A LINHA NA PLANILHA 
    planilha.append(dados) 

dadosXLSX.save('CAT.xlsx') 

