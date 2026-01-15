# Inventory Management API -- Desafio Técnico

##  Visão Geral

Este projeto implementa uma **API RESTful** para processamento
automatizado de relatórios mensais de estoque em PDF. O pipeline é
totalmente desacoplado, seguindo o fluxo:

**Download PDF → Extração → Tratamento (Pandas) → Envio HTTP →
Persistência via API**

Não há frontend --- o consumo é feito via API e Swagger.

------------------------------------------------------------------------

##  Setup

### Requisitos

-   Python **3.13**
-   Git
-   Navegador (para Swagger)

### Criar ambiente virtual

``` bash
./setup.bat
```



------------------------------------------------------------------------

##  Execução da Automação

### 1- Download dos PDFs (Playwright)

Os relatórios são baixados automaticamente do Kaggle e salvos em:

    data/raw/pdfs/

Execute:

``` bash
python automation/download_pdfs.py
```

------------------------------------------------------------------------

### 2- Extração e Tratamento dos Dados

-   Extração do layout tabular via **PDFPlumber**
-   Normalização e validação com **Pandas**
-   Geração de dataset estruturado

Execute:

``` bash
python automation/extract_pdf.py
```

Os dados tratados serão salvos em:

    data/processed/

------------------------------------------------------------------------

### 3- Envio dos Dados para a API

Após o tratamento, os dados são enviados via HTTP para a API:

``` bash
python automation/ingest.py
```

A automação **não grava diretamente no banco** --- a API é a única
responsável pela persistência.

------------------------------------------------------------------------

## Execução da API

### Iniciar servidor FastAPI

``` bash
uvicorn app.main:app --reload
```

### Acessar Swagger

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

##  Testes via Swagger

O Swagger permite testar completamente a API:

### Endpoints disponíveis

-   **POST** `/api/ingest`\
    Ingestão dos dados tratados

-   **GET** `/api/inventory`\
    Lista todos os produtos

-   **GET** `/api/stock`\
    Consulta estoque disponível

-   **GET** `/api/history?month=YYYY-MM`\
    Histórico mensal

-   **POST** `/api/withdraw`\
    Registrar saída de produto

Todos os endpoints possuem: - Descrição funcional - Parâmetros
documentados - Exemplos de payload e resposta

------------------------------------------------------------------------

##  Arquitetura

-   FastAPI (API REST)
-   SQLAlchemy (ORM)
-   Pydantic (Validação)
-   SQLite (Persistência)
-   Playwright (Automação)
-   Pandas (Tratamento de dados)
-   PDFPlumber (Extração PDF)

Arquitetura baseada em **MVC**, com separação clara entre: - Routers -
Schemas - Services - Models - Automação

------------------------------------------------------------------------

##  Autor

**Gabriel Teixeira**
