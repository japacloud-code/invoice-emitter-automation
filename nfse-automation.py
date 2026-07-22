"""
Automação de emissão de notas fiscais utilizando PyAutoGUI.

Fluxo:
1. Lê uma planilha CSV contendo os dados dos clientes.
2. Abre o navegador e realiza login no emissor.
3. Percorre cada linha da planilha.
4. Preenche automaticamente os dados da nota fiscal.
5. Finaliza a emissão e segue para o próximo registro.

Autor: Nícolas Lobato Moreira
Data: 2026
"""

import time
import pandas as pd
import pyautogui

# =====================================================
# CONFIGURAÇÕES INICIAIS
# =====================================================

# Medida de segurança:
# Caso o mouse seja movido para o canto superior esquerdo da tela,
# o script será interrompido imediatamente.
pyautogui.FAILSAFE = True

# =====================================================
# LEITURA DA PLANILHA
# =====================================================

# Carrega o arquivo CSV mantendo todos os campos como texto.
# Isso evita problemas com CPF, valores e zeros à esquerda.
tabela = pd.read_csv(
    "clientes.csv", # Arquivo .csv
    encoding="latin-1",
    dtype=str
)

print(f"Total de linhas a serem processadas: {len(tabela)}")

# =====================================================
# ABERTURA DO NAVEGADOR
# =====================================================

# Abre o Google Chrome apenas uma vez antes do processamento.
pyautogui.press("win")
time.sleep(3)

pyautogui.write("chrome")
time.sleep(3)

pyautogui.press("enter")
time.sleep(4)

# Seleciona a janela do navegador.
pyautogui.click(x=393, y=494)

# =====================================================
# LOGIN NO SISTEMA
# =====================================================

# Realiza o login somente uma vez.
time.sleep(3)

pyautogui.click(x=267, y=335)
pyautogui.press("tab")
pyautogui.press("tab")

time.sleep(3)
pyautogui.press("enter")

# Aguarda o carregamento completo do sistema.
time.sleep(8)

# =====================================================
# PROCESSAMENTO DAS NOTAS FISCAIS
# =====================================================

# Percorre todas as linhas do arquivo CSV.
# Cada linha representa uma nota fiscal a ser emitida.
for index, linha in tabela.iterrows():

    # ---------------------------------------------
    # Obtém os dados da linha atual
    # ---------------------------------------------

    # Segunda coluna: valor da nota.
    valor_pagamento = str(linha.iloc[1]).strip()

    # Terceira coluna: CPF do cliente.
    cpf_cliente = str(linha.iloc[2]).strip()

    # =================================================
    # ETAPA 1 - Dados do tomador
    # =================================================

    # Inicia uma nova emissão de nota fiscal.
    pyautogui.click(x=844, y=131)
    pyautogui.click(x=576, y=241)

    # =================================================
    # ETAPA 2 - Dados do serviço
    # =================================================

    # Preenche informações iniciais da nota.
    time.sleep(5)

    pyautogui.click(x=148, y=396)
    pyautogui.write("") # Data
    pyautogui.press("tab")

    time.sleep(5)

    pyautogui.scroll(-750)

    time.sleep(2)

    # Seleciona opções obrigatórias do formulário.
    pyautogui.click()
    pyautogui.press("down")
    time.sleep(2)
    pyautogui.press("enter")

    pyautogui.scroll(-300)

    time.sleep(2)

    # Campo CPF do tomador.
    pyautogui.click(x=117, y=392)
    pyautogui.press("tab")

    time.sleep(2)

    # Digita o CPF correspondente à linha atual.
    pyautogui.write(cpf_cliente)

    time.sleep(2)

    pyautogui.press("tab")

    time.sleep(2)

    pyautogui.scroll(-600)

    time.sleep(2)

    # Avança para a próxima etapa.
    pyautogui.click(x=1213, y=522)

    # =================================================
    # ETAPA 3 - SEGUNDA TELA
    # =================================================

    # Preenche município, código do serviço e descrição.
    time.sleep(3)

    pyautogui.click(x=660, y=437)
    time.sleep(2)

    pyautogui.write("") # Cidade

    time.sleep(5)
    pyautogui.press("enter")

    time.sleep(3)

    pyautogui.scroll(-200)

    time.sleep(3)

    pyautogui.click(x=423, y=439)
    pyautogui.write("") # Códigos do Emissor

    time.sleep(3)
    pyautogui.press("enter")

    time.sleep(5)

    pyautogui.click(x=77, y=524)

    time.sleep(3)
    pyautogui.press("enter")

    time.sleep(5)

    pyautogui.click(x=88, y=730)

    time.sleep(4)

    # Descrição do serviço prestado.
    pyautogui.write("") # Tipo de Serviço

    time.sleep(5)

    pyautogui.scroll(-10000)
    pyautogui.scroll(-10000)

    time.sleep(4)

    # Avança para a terceira tela.
    pyautogui.click(x=1208, y=479)

    # =================================================
    # ETAPA 4 - TERCEIRA TELA
    # =================================================

    # Preenche o valor da nota fiscal.
    time.sleep(4)

    pyautogui.click(x=249, y=441)

    time.sleep(2)

    pyautogui.write(valor_pagamento)

    time.sleep(5)

    pyautogui.scroll(-4000)

    time.sleep(3)

    # Configuração de tributação.
    pyautogui.click(x=74, y=346)

    time.sleep(3)

    pyautogui.scroll(-4000)

    time.sleep(3)

    pyautogui.click(x=176, y=216)
    pyautogui.press("down")

    time.sleep(2)

    pyautogui.press("enter")

    time.sleep(3)

    pyautogui.click(x=207, y=316)
    pyautogui.press("down")

    time.sleep(2)

    pyautogui.press("enter")

    time.sleep(2)

    pyautogui.scroll(-4000)

    time.sleep(2)

    # Define a alíquota utilizada.
    pyautogui.click(x=77, y=399)
    pyautogui.press("tab")
    pyautogui.press("tab")
    pyautogui.write("1000")

    time.sleep(3)

    # Avança para a última tela.
    pyautogui.click(x=1220, y=568)

    # =================================================
    # ETAPA 5 - FINALIZAÇÃO
    # =================================================

    # Retorna ao topo da página.
    time.sleep(3)

    pyautogui.scroll(-100000000)
    pyautogui.scroll(-100000000)
    pyautogui.scroll(-100000000)
    pyautogui.scroll(-100000000)

    time.sleep(3)

    # Finaliza a emissão da nota atual.
    pyautogui.click(x=1205, y=478)

    time.sleep(3)

# =====================================================
# FIM DO PROCESSAMENTO
# =====================================================

print("Processamento concluído com sucesso.")