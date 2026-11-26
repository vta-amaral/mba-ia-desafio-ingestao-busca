# Ingestão e Busca Semântica com LangChain e Postgres

Meu desafio do MBA: pego um PDF, quebro em pedaços, salvo os embeddings no Postgres com pgVector e faço um chat no terminal que responde só com o que tem no PDF. Se a resposta não estiver lá, ele avisa que não sabe em vez de inventar.

## O que usei

- Python 3.12 + LangChain 0.3
- Postgres 17 com pgVector, rodando no Docker
- Gemini como provedor (usei o plano gratuito):
  - embeddings: `models/gemini-embedding-2`
  - LLM: `gemini-3.5-flash-lite`

## Antes de começar

Você vai precisar de:

- Python 3.12
- Docker Desktop
- Uma chave do Gemini, que dá pra gerar em https://aistudio.google.com/apikey

## Rodando o projeto

**1. Ambiente virtual e dependências**

```
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Use o 3.12 mesmo. Testei no 3.14 e as versões do `requirements.txt` não se dão bem com ele.

**2. Variáveis de ambiente**

```
cp .env.example .env
```

Abra o `.env` e coloque sua `GOOGLE_API_KEY`. O resto já está preenchido.

**3. Banco**

```
docker compose up -d
```

Comigo a extensão `vector` não foi criada sozinha na primeira vez. Se acontecer com você também:

```
docker exec postgres_rag psql -U postgres -d rag -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

**4. Ingestão do PDF**

```
python src/ingest.py
```

Vai aparecer quantos chunks foram gravados (aqui deu 67).

**5. Chat**

```
python src/chat.py
```

Pergunte o que quiser e digite `sair` quando cansar.

## Como fica

```
PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: R$ 10.000.000,00

PERGUNTA: Qual é a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

## Coisas que aprendi no caminho

- Comecei com o `gemini-embedding-001`, mas no plano gratuito ele estourou o limite de tokens por minuto mandando os 67 chunks de uma vez. Troquei pelo `gemini-embedding-2` e passou numa chamada só.
- Se trocar o modelo de embedding, apague o banco (`docker compose down -v`) e rode a ingestão de novo. Vetores de modelos diferentes não conversam entre si, mesmo quando têm o mesmo tamanho.
