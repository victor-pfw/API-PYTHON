from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# Inicializar a aplicação FastAPI
app = FastAPI(
    title="API de Produtos",
    description="API para gerenciar um catálogo de produtos",
    version="1.0.0"
)

# Modelo Pydantic para Produto
class ProdutoBase(BaseModel):
    nome: str = Field(..., min_length=1, max_length=100, description="Nome do produto")
    descricao: Optional[str] = Field(None, max_length=500, description="Descrição do produto")
    preco: float = Field(..., gt=0, description="Preço do produto")
    quantidade: int = Field(..., ge=0, description="Quantidade em estoque")
    categoria: Optional[str] = Field(None, description="Categoria do produto")

class Produto(ProdutoBase):
    id: int
    data_criacao: datetime
    data_atualizacao: datetime

    class Config:
        from_attributes = True

# Banco de dados fictício (em memória)
produtos_db: List[dict] = [
    {
        "id": 1,
        "nome": "Notebook",
        "descricao": "Notebook de alta performance",
        "preco": 3500.00,
        "quantidade": 10,
        "categoria": "Eletrônicos",
        "data_criacao": datetime.now(),
        "data_atualizacao": datetime.now()
    },
    {
        "id": 2,
        "nome": "Mouse",
        "descricao": "Mouse sem fio",
        "preco": 50.00,
        "quantidade": 100,
        "categoria": "Periféricos",
        "data_criacao": datetime.now(),
        "data_atualizacao": datetime.now()
    }
]

# Contador de IDs
proximo_id = 3

# ============= ENDPOINTS =============

@app.get("/", tags=["Root"])
def read_root():
    """Endpoint raiz da API"""
    return {
        "mensagem": "Bem-vindo à API de Produtos",
        "versao": "1.0.0",
        "endpoints": {
            "GET /produtos": "Listar todos os produtos",
            "GET /produtos/{id}": "Obter um produto específico",
            "GET /produtos/estoque/baixo": "Listar produtos com estoque baixo",
            "POST /produtos": "Criar um novo produto",
            "POST /produtos/{id}/desconto": "Aplicar desconto a um produto",
            "PUT /produtos/{id}": "Atualizar um produto",
            "DELETE /produtos/{id}": "Deletar um produto",
            "GET /produtos/stats/resumo": "Obter estatísticas dos produtos"
        }
    }

# GET - Listar todos os produtos
@app.get("/produtos", response_model=List[Produto], tags=["Produtos"])
def listar_produtos(
    skip: int = Query(0, ge=0, description="Número de registros a pular"),
    limit: int = Query(10, ge=1, le=100, description="Número máximo de registros"),
    categoria: Optional[str] = Query(None, description="Filtrar por categoria")
):
    """Retorna uma lista de todos os produtos com suporte a paginação e filtro"""
    produtos_filtrados = produtos_db
    
    if categoria:
        produtos_filtrados = [p for p in produtos_filtrados if p["categoria"] == categoria]
    
    return produtos_filtrados[skip:skip + limit]

# GET - Obter um produto específico
@app.get("/produtos/{produto_id}", response_model=Produto, tags=["Produtos"])
def obter_produto(
    produto_id: int = Path(..., gt=0, description="ID do produto")
):
    """Retorna um produto específico pelo ID"""
    for produto in produtos_db:
        if produto["id"] == produto_id:
            return produto
    
    raise HTTPException(
        status_code=404,
        detail=f"Produto com ID {produto_id} não encontrado"
    )

# POST - Criar um novo produto
@app.post("/produtos", response_model=Produto, status_code=201, tags=["Produtos"])
def criar_produto(produto: ProdutoBase):
    """Cria um novo produto no catálogo"""
    global proximo_id
    
    novo_produto = {
        "id": proximo_id,
        "nome": produto.nome,
        "descricao": produto.descricao,
        "preco": produto.preco,
        "quantidade": produto.quantidade,
        "categoria": produto.categoria,
        "data_criacao": datetime.now(),
        "data_atualizacao": datetime.now()
    }
    
    produtos_db.append(novo_produto)
    proximo_id += 1
    
    return novo_produto

# PUT - Atualizar um produto
@app.put("/produtos/{produto_id}", response_model=Produto, tags=["Produtos"])
def atualizar_produto(
    produto_id: int = Path(..., gt=0, description="ID do produto"),
    produto_atualizado: ProdutoBase = None
):
    """Atualiza um produto existente"""
    for i, produto in enumerate(produtos_db):
        if produto["id"] == produto_id:
            produtos_db[i].update({
                "nome": produto_atualizado.nome,
                "descricao": produto_atualizado.descricao,
                "preco": produto_atualizado.preco,
                "quantidade": produto_atualizado.quantidade,
                "categoria": produto_atualizado.categoria,
                "data_atualizacao": datetime.now()
            })
            return produtos_db[i]
    
    raise HTTPException(
        status_code=404,
        detail=f"Produto com ID {produto_id} não encontrado"
    )

# DELETE - Deletar um produto
@app.delete("/produtos/{produto_id}", status_code=204, tags=["Produtos"])
def deletar_produto(
    produto_id: int = Path(..., gt=0, description="ID do produto")
):
    """Deleta um produto do catálogo"""
    for i, produto in enumerate(produtos_db):
        if produto["id"] == produto_id:
            produtos_db.pop(i)
            return
    
    raise HTTPException(
        status_code=404,
        detail=f"Produto com ID {produto_id} não encontrado"
    )

# Modelo para aplicar desconto
class Desconto(BaseModel):
    percentual: float = Field(..., gt=0, le=100, description="Percentual de desconto (0-100)")

# POST - Aplicar desconto a um produto
@app.post("/produtos/{produto_id}/desconto", response_model=Produto, tags=["Produtos"])
def aplicar_desconto(
    produto_id: int = Path(..., gt=0, description="ID do produto"),
    desconto: Desconto = None
):
    """Aplica um desconto percentual ao preço do produto"""
    for i, produto in enumerate(produtos_db):
        if produto["id"] == produto_id:
            preco_original = produto["preco"]
            valor_desconto = (preco_original * desconto.percentual) / 100
            novo_preco = preco_original - valor_desconto
            
            produtos_db[i]["preco"] = round(novo_preco, 2)
            produtos_db[i]["data_atualizacao"] = datetime.now()
            
            return {
                **produtos_db[i],
                "_desconto_aplicado": {
                    "percentual": desconto.percentual,
                    "preco_original": preco_original,
                    "preco_final": novo_preco
                }
            }
    
    raise HTTPException(
        status_code=404,
        detail=f"Produto com ID {produto_id} não encontrado"
    )

# GET - Produtos com estoque baixo
@app.get("/produtos/estoque/baixo", response_model=List[Produto], tags=["Estoque"])
def produtos_estoque_baixo(
    limite: int = Query(5, ge=0, description="Limite mínimo de quantidade em estoque")
):
    """Retorna lista de produtos com quantidade em estoque abaixo do limite especificado"""
    produtos_baixo_estoque = [p for p in produtos_db if p["quantidade"] <= limite]
    
    if not produtos_baixo_estoque:
        return []
    
    return produtos_baixo_estoque

# Endpoint para estatísticas
@app.get("/produtos/stats/resumo", tags=["Estatísticas"])
def obter_estatisticas():
    """Retorna estatísticas sobre os produtos"""
    if not produtos_db:
        return {
            "total_produtos": 0,
            "valor_total_estoque": 0,
            "quantidade_total": 0
        }
    
    valor_total = sum(p["preco"] * p["quantidade"] for p in produtos_db)
    quantidade_total = sum(p["quantidade"] for p in produtos_db)
    
    return {
        "total_produtos": len(produtos_db),
        "valor_total_estoque": round(valor_total, 2),
        "quantidade_total": quantidade_total,
        "preco_medio": round(valor_total / len(produtos_db), 2)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
