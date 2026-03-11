# API de Gerenciamento de Produtos com FastAPI

Uma API robusta para gerenciar um catálogo de produtos com operações CRUD completas.

## 🚀 Features

- ✅ **GET** - Listar e filtrar produtos
- ✅ **POST** - Criar novos produtos
- ✅ **PUT** - Atualizar produtos existentes
- ✅ **DELETE** - Remover produtos
- ✅ **Validação de dados** com Pydantic
- ✅ **Documentação automática** com Swagger UI
- ✅ **Tratamento de erros** robusto
- ✅ **Paginação** nos endpoints GET
- ✅ **Filtros** por categoria

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

## 🛠️ Instalação

1. **Clone ou navegue até o diretório do projeto:**
   ```bash
   cd API_Python
   ```

2. **Crie um ambiente virtual (recomendado):**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Como Executar

```bash
python main.py
```

A API estará acessível em `http://localhost:8000`

## 📚 Documentação da API

### Endpoints Disponíveis

#### 1. **Listar Produtos**
```http
GET /produtos
```
**Parâmetros de Query:**
- `skip` (opcional): Número de registros a pular (padrão: 0)
- `limit` (opcional): Número máximo de registros (padrão: 10, máx: 100)
- `categoria` (opcional): Filtrar por categoria

**Exemplo:**
```bash
curl http://localhost:8000/produtos?skip=0&limit=10&categoria=Eletrônicos
```

**Resposta:**
```json
[
  {
    "id": 1,
    "nome": "Notebook",
    "descricao": "Notebook de alta performance",
    "preco": 3500.0,
    "quantidade": 10,
    "categoria": "Eletrônicos",
    "data_criacao": "2024-01-15T10:30:00",
    "data_atualizacao": "2024-01-15T10:30:00"
  }
]
```

#### 2. **Obter Produto Específico**
```http
GET /produtos/{id}
```

**Exemplo:**
```bash
curl http://localhost:8000/produtos/1
```

#### 3. **Criar Novo Produto**
```http
POST /produtos
Content-Type: application/json

{
  "nome": "Teclado Mecânico",
  "descricao": "Teclado RGB com switches mecânicos",
  "preco": 250.00,
  "quantidade": 50,
  "categoria": "Periféricos"
}
```

**Exemplo com curl:**
```bash
curl -X POST http://localhost:8000/produtos \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Teclado Mecânico",
    "descricao": "Teclado RGB com switches mecânicos",
    "preco": 250.00,
    "quantidade": 50,
    "categoria": "Periféricos"
  }'
```

#### 4. **Atualizar Produto**
```http
PUT /produtos/{id}
Content-Type: application/json

{
  "nome": "Notebook Atualizado",
  "descricao": "Descrição atualizada",
  "preco": 4000.00,
  "quantidade": 15,
  "categoria": "Eletrônicos"
}
```

**Exemplo com curl:**
```bash
curl -X PUT http://localhost:8000/produtos/1 \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Notebook Atualizado",
    "descricao": "Descrição atualizada",
    "preco": 4000.00,
    "quantidade": 15,
    "categoria": "Eletrônicos"
  }'
```

#### 5. **Deletar Produto**
```http
DELETE /produtos/{id}
```

**Exemplo:**
```bash
curl -X DELETE http://localhost:8000/produtos/1
```

#### 6. **Obter Estatísticas**
```http
GET /produtos/stats/resumo
```

**Resposta:**
```json
{
  "total_produtos": 2,
  "valor_total_estoque": 205000.0,
  "quantidade_total": 150,
  "preco_medio": 1750.0
}
```

## 🌐 Swagger UI

Acesse a documentação interativa e teste a API em tempo real:

```
http://localhost:8000/docs
```

Você também pode acessar a documentação alternativa (ReDoc):
```
http://localhost:8000/redoc
```

## 📋 Modelo de Dados

### Produto

| Campo | Tipo | Descrição | Obrigatório |
|-------|------|-----------|------------|
| id | int | Identificador único | Não (gerado) |
| nome | string | Nome do produto (1-100 caracteres) | Sim |
| descricao | string | Descrição (até 500 caracteres) | Não |
| preco | float | Preço (maior que 0) | Sim |
| quantidade | int | Quantidade em estoque (≥ 0) | Sim |
| categoria | string | Categoria do produto | Não |
| data_criacao | datetime | Data de criação | Automática |
| data_atualizacao | datetime | Data de última atualização | Automática |

## 🔍 Exemplos de Uso com Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Listar todos os produtos
response = requests.get(f"{BASE_URL}/produtos")
produtos = response.json()
print(produtos)

# Obter um produto específico
response = requests.get(f"{BASE_URL}/produtos/1")
produto = response.json()
print(produto)

# Criar um novo produto
novo_produto = {
    "nome": "Monitor 4K",
    "descricao": "Monitor ultra HD",
    "preco": 1200.00,
    "quantidade": 20,
    "categoria": "Alcessórios"
}
response = requests.post(f"{BASE_URL}/produtos", json=novo_produto)
produto_criado = response.json()
print(produto_criado)

# Atualizar um produto
produto_atualizado = {
    "nome": "Monitor 4K Pro",
    "descricao": "Monitor ultra HD profissional",
    "preco": 1500.00,
    "quantidade": 15,
    "categoria": "Periféricos"
}
response = requests.put(f"{BASE_URL}/produtos/1", json=produto_atualizado)
print(response.json())

# Deletar um produto
response = requests.delete(f"{BASE_URL}/produtos/1")
print(f"Status: {response.status_code}")
```

## ⚙️ Estrutura do Projeto

```
API_Python/
├── main.py                 # Arquivo principal da API
├── requirements.txt        # Dependências do projeto
└── README.md              # Este arquivo
```

## 🛡️ Tratamento de Erros

A API retorna erros HTTP apropriados:

- **404 Not Found**: Produto não encontrado
- **400 Bad Request**: Dados inválidos
- **201 Created**: Produto criado com sucesso (POST)
- **204 No Content**: Produto deletado com sucesso (DELETE)

## 📝 Notas Importantes

- Os dados são armazenados em memória, então serão perdidos quando a API reiniciar
- Para persistência de dados, considere integrar um banco de dados como SQLite, PostgreSQL ou MongoDB
- A API está configurada para aceitar requisições de qualquer origem

## 🚀 Próximas Etapas

Para expandir este projeto, você pode:
1. Integrar com um banco de dados (SQLAlchemy + PostgreSQL/SQLite)
2. Adicionar autenticação e autorização (JWT)
3. Implementar cache com Redis
4. Adicionar testes automatizados (pytest)
5. Implementar logging detalhado
6. Adicionar rate limiting

## 📝 Licença

Este projeto é fornecido como está para fins educacionais.
