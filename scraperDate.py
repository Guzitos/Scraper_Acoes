from selenium import webdriver
from selenium.webdriver.common.by import By
import time, csv

def coletar_dados():
    navegador = webdriver.Chrome()
    navegador.maximize_window()
    coletados = 0
    limite = 10
    produtos = []

    while coletados < limite:
        navegador.get("https://investidor10.com.br/acoes/rankings/maiores-altas-30-dias")
        time.sleep(2)
        cards = navegador.find_elements(By.CLASS_NAME, "odd")

        if not cards:
            break

        for card in cards:
            if coletados >= limite:
                break

            ticker = card.find_element(By.CLASS_NAME, "font-semibold").text
            variacao = card.find_element(By.CLASS_NAME, "variation-up").text
            valor_mercado = card.find_element(By.CLASS_NAME, "money").text
            setor = card.find_element(By.CLASS_NAME, "text").text
            margem_liquida = card.find_element(By.CLASS_NAME, "percent").text
            p_vp = card.find_element(By.CLASS_NAME, "decimal").text
            pl = card.find_element(By.CLASS_NAME, "sorting ").text
            image = card.find_element(By.CLASS_NAME, "ticker-img").text

            produtos.append({
                "ticker": ticker,
                "variacao": variacao,
                "valor_mercado": valor_mercado,
                "setor": setor,
                "margem_liquida": margem_liquida,
                "p_vp": p_vp,
                "pl": pl,
                "image": image,
            })
            coletados += 1


    # Salvar os dados no CSV
    with open("dados_acoes.csv", mode="w", newline="", encoding="utf-8") as file:
        fieldnames = ["ticker", "variacao", "valor_mercado", "setor", "margem_liquida", "p_vp", "pl", "image"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(produtos)

    navegador.quit()


coletar_dados()
