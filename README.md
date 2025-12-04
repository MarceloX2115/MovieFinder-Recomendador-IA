# 🎬 MovieFinder: Sistema de Recomendação Semântica

## Sobre o Projeto
O MovieFinder é um sistema de recomendação semântico de filmes que sugere títulos com base nas preferências do usuário. Diferente de sistemas tradicionais, ele interpreta o significado do texto digitado pelo usuário e oferece recomendações personalizadas, considerando gênero, temática, estilo e outros aspectos semânticos dos filmes.

Este projeto foi desenvolvido com fins educacionais, com o objetivo de aplicar conceitos de **inteligência artificial**, **processamento de linguagem natural** e **desenvolvimento web** em um contexto prático e didático.

---

## Objetivo
O objetivo principal do MovieFinder é desenvolver uma aplicação capaz de oferecer recomendações personalizadas de filmes utilizando tecnologias modernas. O projeto visa proporcionar aprendizado prático em inteligência artificial, **bancos de dados vetoriais**, interfaces web e **embeddings**, servindo como estudo e exercício de aplicação desses conceitos em um sistema funcional.

---

## Tecnologias Usadas
O projeto foi desenvolvido utilizando as seguintes tecnologias:

* **Python:** Linguagem principal, responsável pelo processamento de dados, geração de embeddings e lógica central do sistema.
* **Google Gemini (`gemini-embedding-001`):** Modelo de Embeddings utilizado para transformar sinopses e consultas em vetores de 768 dimensões.
* **Supabase (PostgreSQL + `pgvector`):** Banco de dados relacional com suporte a vetores, utilizado para armazenar informações dos filmes e realizar buscas por similaridade semântica.
* **Streamlit:** Framework para construção da interface web, permitindo interação rápida e visual com o usuário.
* **Embeddings:** Representações vetoriais dos filmes que possibilitam medir a similaridade semântica entre textos.

---

## Funcionalidades
* **Entrada de texto do usuário:** O usuário indica o tipo de filme desejado.
* **Busca semântica:** Conversão do texto em embedding e busca por similaridade no banco de dados para identificar filmes com características semelhantes.
* **Exibição de recomendações:** Resultados personalizados são exibidos na interface web.
* **Sistema eficiente e escalável:** Capaz de interpretar o gosto do usuário de forma inteligente.

---

## Arquitetura da Solução
O MovieFinder possui uma arquitetura em camadas, organizada para eficiência e integração, seguindo o fluxo mínimo exigido: 

* **Interface Web (Streamlit):** Recebe o texto do usuário (**Entrada**).
* **Processamento em Python:** Converte o texto em embeddings (**Geração de embedding**) e organiza requisições ao banco.
* **Banco Vetorial (Supabase + pg_vector):** Armazena embeddings e realiza buscas por similaridade (**Consulta ao banco vetorial**).
* **Resultado:** Filmes semanticamente próximos são retornados e exibidos na interface (**Saída**).

---

## Como Executar (Passo a Passo)

### 1. Configuração Inicial

* **Pré-requisitos:** Python 3.11, Chave de API do Google Gemini, Credenciais do Supabase.

# Cria e ativa o ambiente virtual
py -3.11 -m venv .venv
.venv\Scripts\activate

### 2. Configuração do Supabase (SQL)

O código SQL para a criação da tabela (`movies`) e da função de busca por similaridade (`match_movies`) deve ser executado no console do Supabase (SQL Editor). Este código é essencial para habilitar a extensão `pgvector` e a busca semântica.

### 3. Ingestão e Execução

1.  **Ingestão (Carga de Dados):** Configure as chaves de API em `workflow/ingest.py` e execute a carga inicial para gerar e indexar os embeddings:
    ```bash
    python workflow/ingest.py
    ```

2.  **Execução da Aplicação:** Inicie o Streamlit. As chaves de API devem estar configuradas em `workflow/recommender_core.py`:
    ```bash
    streamlit run src/app_streamlit.py
    ```

---

## Link do Vídeo (Obrigatório)

(https://youtu.be/COJoSm_inX0?si=h-eAcDfXq98ILioR)

---

## Prints ou GIFs do Funcionamento

**Os prints foram colocados na pasta Prints**

---

### Criadores
* Marcelo Sampaio
* Petrick Gomes
