# VagaMatch

API que lê um currículo em PDF, encontra as vagas mais compatíveis e usa IA para explicar o match e sugerir ajustes no currículo.

> 🚧 Em construção: projeto de portfólio com foco em IA aplicada e automação.

## O que a API faz

1. **IDP:** recebe um currículo em PDF e extrai habilidades e experiências em JSON.
2. **Busca vetorial:** guarda vagas no PostgreSQL com embeddings (pgvector).
3. **RAG:** `POST /match` encontra as vagas mais parecidas com o currículo e a IA explica o porquê de cada uma.
4. **Agent de IA:** `POST /agent/analyze` usa ferramentas para analisar os gaps entre o currículo e a vaga.
5. **Armazenamento:** PDFs no AWS S3 e histórico de análises no MongoDB.

## Stack

- Python 3.11+ e FastAPI
- PostgreSQL + pgvector e SQLAlchemy
- sentence-transformers (`all-MiniLM-L6-v2`) para embeddings
- API da Anthropic (Claude) para IA generativa e Agent
- MongoDB, AWS S3 e Docker

## Como rodar

Pré-requisitos: Python 3.11+.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
cp .env.example .env            # depois preencha as variáveis
uvicorn app.main:app --reload
```

Acesse a documentação interativa em http://127.0.0.1:8000/docs.
