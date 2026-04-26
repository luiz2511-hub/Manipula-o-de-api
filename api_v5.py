import requests
import openpyxl 

cartasXLSX = openpyxl.Workbook() 

cartasXLSX.create_sheet('CARTA') 

planilha = cartasXLSX['CARTA'] 

planilha.append(['SUCESSO', 'ID DO DECK', 'RESTANTE', 'EMBARALHADA']) 

url = "https://deckofcardsapi.com/api/deck/new/shuffle/?deck_count=1" 

resposta = requests.get(url) 

if resposta.status_code == 200: 
    carta = resposta.json() 

    dados = [
        carta['success'], 
        carta['deck_id'], 
        carta['remaining'], 
        carta['shuffled']
    ] 
    planilha.append(dados) 

cartasXLSX.save('CARTAS.xlsx')     

