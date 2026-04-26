import requests 
import openpyxl 

arquivo = openpyxl.Workbook() 
arquivo.create_sheet('GENERO') 
planilha = arquivo['GENERO'] 

planilha.append(['NOME', 'GENERO', 'CHANCE(%)']) 

def consultar_genero(nome): 
    url = "https://api.genderize.io" 
    params = {'name':nome} 
    resposta = requests.get(url, params=params) 
    if resposta.status_code == 200: 
        return resposta.json() 
    else: 
        return None 


lista_nomes = ['ana', 'maria', 'joão', 'luiz', 'pedro'] 

for nome in lista_nomes: 
    dados = consultar_genero(nome) 
    if dados: 
        genero = dados.get('gender', 'Não encontrado')
        chance = dados.get('probability', 0 )* 100 
        planilha.append([nome, genero, round (chance, 2)]) 

arquivo.save('GENERO_PESSOAS.xlsx')