import os, re
from playwright.sync_api import Playwright, sync_playwright


def listar_arquivos(diretorio: str) -> list[str]:
    if not os.path.exists(diretorio):
        return []

    return [
        arquivo
        for arquivo in os.listdir(diretorio)
        if os.path.isfile(os.path.join(diretorio, arquivo))
    ]


def handle_response(response, path):
    body = response.body()
    with open(path, "wb") as f:
        f.write(body)


def run(playwright: Playwright, path: str) -> None:
    # Listar de arquivos já baixados
    buscar = listar_arquivos(path)
    
    # Início do código de automação para baixar arquivos da Kaggle
    # Iniciar o navegador e navegar até a página de datasets da Kaggle
    browser = playwright.chromium.launch(headless=False, channel="chrome")
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    
    # Navegar até a página do dataset para baixar os arquivos desejados
    page.goto("https://www.kaggle.com/datasets/ayoubcherguelaine/company-documents-dataset")
    page.get_by_text("CompanyDocuments").click()
    page.wait_for_load_state("load")
    page.get_by_text("Inventory Report").nth(2).click()
    page.wait_for_load_state("load")
    page.get_by_text("monthly").first.click()
    page.wait_for_load_state("load")
    page.wait_for_load_state("networkidle")
    page.wait_for_load_state("domcontentloaded")
    # page.get_by_text("monthly23 files").wait_for(state='visible', timeout=10000)
    page.get_by_text(re.compile(r"^monthly\d+\sfiles$", re.IGNORECASE)).wait_for(state='visible', timeout=10000)
    page.get_by_text("monthly").nth(1).click()
    page.wait_for_load_state("load")
    page.wait_for_load_state("networkidle")
    page.wait_for_load_state("domcontentloaded")
    
    # Seletor dos arquivos disponíveis para download
    arquivos = page.locator('#site-content > div:nth-child(2) > div > div.sc-dBKbBc.gmEQgy > div > div.sc-ceUeOH.jrGWmT > div.sc-huUlgU.fBfAHW > div > div > div.sc-iFupr.jxFDZG > div > div.sc-bwWHWo.neVBS > div > div')
    arquivos.nth(1).locator("div.sc-sHiZD.cTsUjE > p").wait_for(state="visible")
    counter = arquivos.count()

    # Lista para armazenar os arquivos disponíveis para download
    download = []
    
    # Coletar os nomes dos arquivos disponíveis para download
    for i in range(counter):
        download.append(arquivos.nth(i).locator("div.sc-sHiZD.cTsUjE > p").inner_text())
    
    # Loop para baixar os arquivos que não estão na lista 'buscar'
    for arquivo in download:
        if arquivo not in buscar:
            print(f'Baixando o arquivo: {arquivo}')
            arq_path = os.path.join(path, arquivo)
            print(arq_path)
            
            # Iniciar o download do arquivo
            # Abrir arquivo e capturar a resposta do PDF
            page.get_by_text(arquivo).first.click()
            # Aguardar o carregamento do iframe do PDF
            # Locator do iframe do PDF
            iframe = page.locator('iframe[title="PDF preview"]')
            # Capturando o URL do PDF a partir do atributo 'src' do iframe
            pdf_url = iframe.get_attribute("src")
            # Capturar a resposta do PDF e salvar o arquivo
            handle_response(page.request.get(pdf_url), arq_path)
    # ---------------------
    context.close()
    browser.close()


def main(path: str = r'data\raw\pdfs') -> None:
    with sync_playwright() as playwright:
        run(playwright, path)
    
    
if __name__ == "__main__":
    main()