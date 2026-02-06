# Bibliotecas = pacotes de codigo
import pyautogui
import time
link_sistema = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1: Entrar no Sistema da empresa
# ABRIR O NAVEGADOR:
pyautogui.press("win")
pyautogui.PAUSE = 1
# DIGITAR O NOME DO NAVEGADOR: 
pyautogui.write("edge")
pyautogui.PAUSE = 1
# ENTRAR
pyautogui.press("enter")
pyautogui.write(link_sistema)
pyautogui.press("enter")
# Fazer uma pause maior para o carregamento do site
time.sleep(3)
# Passo 2: Fazer Login
# Clicar no campo de email
pyautogui.click(x=1257, y=380)
pyautogui.write("pythonimpressinador@gmail.com")
pyautogui.press("tab")
pyautogui.write("minhasenha")
pyautogui.press("tab")
pyautogui.press("enter") 
time.sleep(4)
# Passo 3: Abrir a base de dados (importar o arquivo)
# Uso do Pandas
# pip install pandas openpyxl
import pandas 
tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:

    # Passo 4: Cadastrar 1 produto

    pyautogui.click(x=1318, y=273)
    codigo = tabela.loc[linha, "codigo"]

    pyautogui.write(codigo)

    pyautogui.press("tab")

    marca = tabela.loc[linha, "marca"]

    pyautogui.write(marca)

    pyautogui.press("tab")

    tipo = tabela.loc[linha, "tipo"]

    pyautogui.write(tipo)

    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])

    pyautogui.write(categoria)

    pyautogui.press("tab")

    preco = str(tabela.loc[linha, "preco_unitario"])

    pyautogui.write(preco)

    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])

    pyautogui.write(custo)

    pyautogui.press("tab")

    obs = str(tabela.loc[linha, "obs"])

    if obs != "nan":

        pyautogui.write(obs)

    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)

# Passo 5: Repetir o passo 4 ate acabar a lista de produtos
