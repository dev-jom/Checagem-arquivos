import os
import time
import json
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import readchar

# 1. Pergunta o título do log
log_title = input("Digite o título do log: ")
log_filename = f"{log_title.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

# 2. Lê os títulos do JSON
with open('json/noticias_lotep.json', encoding='utf-8') as f:
    noticias = json.load(f)
titulos = [n['titulo_noticia'] for n in noticias]

# 3. Inicia o log
log_lines = []
log_lines.append("_" * 60)
log_lines.append(log_title)
log_lines.append(f"Data do Teste: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
log_lines.append("")

# 4. Inicia o navegador e faz login
print('# INICIANDO O NAVEGADOR #')
servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

print('Acessando o CMS')
navegador.get('https://homolog-lotep.maxima.inf.br/cms')

WebDriverWait(navegador, 10).until(
    EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/form/div[1]/input'))
)
navegador.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/form/div[1]/input').send_keys('suporte@maxima.inf.br')
navegador.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/form/div[2]/input').send_keys('r<nO$=33rc3M}')

botao_login = WebDriverWait(navegador, 10).until(
    EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/form/div[3]/div[2]/button'))
)
botao_login.click()

# Aguarda e entra no módulo de notícias
menu_item = WebDriverWait(navegador, 10).until(
    EC.element_to_be_clickable((By.XPATH, '/html/body/div/aside/div/section/ul/li[2]/a'))
)
menu_item.click()
time.sleep(2)

# 5. Para cada título, preenche o campo de busca e aguarda resposta do usuário
for titulo in titulos:
    # Preenche o campo de busca
    campo_busca = WebDriverWait(navegador, 10).until(
        EC.presence_of_element_located((By.XPATH, '/html/body/div/div/section[2]/div/div/div/div[2]/div/div[3]/label/input'))
    )
    campo_busca.clear()
    campo_busca.send_keys(titulo)
    print(f"\nPesquisando: {titulo}")
    print("Pressione [Enter] para 'Presente na Estrutura' ou [Backspace] para 'Não Presente na Estrutura'")

    while True:
        key = readchar.readkey()
        if key == readchar.key.ENTER:
            resultado = "Presente na Estrutura"
            break
        elif key == readchar.key.BACKSPACE:
            resultado = "Não Presente na Estrutura"
            break

    log_lines.append(f"{titulo} ({resultado})")

# 6. Salva o log
with open(log_filename, 'w', encoding='utf-8') as f:
    f.write('\n'.join(log_lines))

print(f"\nLog salvo em: {log_filename}")

input("Pressione Enter para fechar o navegador...")
navegador.quit()











#import os
#import time
#from selenium import webdriver
#from selenium.webdriver.common.by import By
#from selenium.webdriver.support.ui import WebDriverWait
#from selenium.webdriver.support import expected_conditions as EC
#from selenium.webdriver.chrome.service import Service
#from webdriver_manager.chrome import ChromeDriverManager

#print('# INICIANDO O NAVEGADOR #')
#servico = Service(ChromeDriverManager().install())
#navegador = webdriver.Chrome(service=servico)

#print('Acessando o CMS')
#navegador.get('https://homolog-lotep.maxima.inf.br/cms')

# Aguarde o campo de e-mail aparecer
#WebDriverWait(navegador, 10).until(
#    EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/form/div[1]/input'))
#)
#navegador.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/form/div[1]/input').send_keys('suporte@maxima.inf.br')
#navegador.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/form/div[2]/input').send_keys('r<nO$=33rc3M}')

# Aguarde o botão de login aparecer e clique
#botao_login = WebDriverWait(navegador, 10).until(
#    EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/form/div[3]/div[2]/button'))
#)
#botao_login.click()

# Opcional: aguarde para ver o resultado antes de fechar
#time.sleep(5)

#menu_item = WebDriverWait(navegador, 10).until(
#    EC.element_to_be_clickable((By.XPATH, '/html/body/div/aside/div/section/ul/li[2]/a'))
#)
#menu_item.click()
#time.sleep(2)

#input("Pressione Enter para fechar o navegador...")

#navegador.quit()