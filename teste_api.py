"""
Script para testar a API de Produtos
Execute este arquivo após iniciar o servidor (python main.py)
"""

import requests
import json
from typing import Optional

BASE_URL = "http://localhost:8000"

class ClienteAPI:
    """Cliente para consumir a API de Produtos"""
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
    
    def listar_produtos(self, skip: int = 0, limit: int = 10, categoria: Optional[str] = None):
        """Lista todos os produtos com filtros opcionais"""
        params = {"skip": skip, "limit": limit}
        if categoria:
            params["categoria"] = categoria
        
        response = requests.get(f"{self.base_url}/produtos", params=params)
        response.raise_for_status()
        return response.json()
    
    def obter_produto(self, produto_id: int):
        """Obtém um produto específico pelo ID"""
        response = requests.get(f"{self.base_url}/produtos/{produto_id}")
        response.raise_for_status()
        return response.json()
    
    def criar_produto(self, nome: str, preco: float, quantidade: int, 
                      descricao: str = None, categoria: str = None):
        """Cria um novo produto"""
        dados = {
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade,
            "descricao": descricao,
            "categoria": categoria
        }
        
        response = requests.post(f"{self.base_url}/produtos", json=dados)
        response.raise_for_status()
        return response.json()
    
    def atualizar_produto(self, produto_id: int, nome: str, preco: float, 
                         quantidade: int, descricao: str = None, categoria: str = None):
        """Atualiza um produto existente"""
        dados = {
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade,
            "descricao": descricao,
            "categoria": categoria
        }
        
        response = requests.put(f"{self.base_url}/produtos/{produto_id}", json=dados)
        response.raise_for_status()
        return response.json()
    
    def deletar_produto(self, produto_id: int):
        """Deleta um produto"""
        response = requests.delete(f"{self.base_url}/produtos/{produto_id}")
        response.raise_for_status()
        return response.status_code == 204
    
    def obter_estatisticas(self):
        """Obtém estatísticas dos produtos"""
        response = requests.get(f"{self.base_url}/produtos/stats/resumo")
        response.raise_for_status()
        return response.json()


def exibir_json(dados):
    """Exibe dados em formato JSON formatado"""
    print(json.dumps(dados, indent=2, default=str, ensure_ascii=False))


def teste_completo():
    """Executa um teste completo da API"""
    cliente = ClienteAPI()
    
    print("=" * 60)
    print("TESTE COMPLETO DA API DE PRODUTOS")
    print("=" * 60)
    
    # 1. Listar produtos
    print("\n1. LISTAR PRODUTOS")
    print("-" * 60)
    try:
        produtos = cliente.listar_produtos(limit=5)
        print(f"✅ Total de produtos retornados: {len(produtos)}")
        for p in produtos:
            print(f"   - {p['nome']} (R$ {p['preco']}) - Estoque: {p['quantidade']}")
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    # 2. Obter um produto específico
    print("\n2. OBTER PRODUTO ESPECÍFICO (ID: 1)")
    print("-" * 60)
    try:
        produto = cliente.obter_produto(1)
        print(f"✅ Produto encontrado:")
        exibir_json(produto)
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    # 3. Criar um novo produto
    print("\n3. CRIAR NOVO PRODUTO")
    print("-" * 60)
    try:
        novo_produto = cliente.criar_produto(
            nome="Monitor Gamer",
            descricao="Monitor 144Hz com tecnologia G-Sync",
            preco=1899.99,
            quantidade=25,
            categoria="Periféricos"
        )
        print(f"✅ Produto criado com sucesso:")
        exibir_json(novo_produto)
        novo_id = novo_produto['id']
    except Exception as e:
        print(f"❌ Erro: {e}")
        novo_id = None
    
    # 4. Atualizar produto
    if novo_id:
        print("\n4. ATUALIZAR PRODUTO")
        print("-" * 60)
        try:
            produto_atualizado = cliente.atualizar_produto(
                produto_id=novo_id,
                nome="Monitor Gamer 240Hz",
                descricao="Monitor 240Hz com tecnologia G-Sync - Versão Profissional",
                preco=2299.99,
                quantidade=20,
                categoria="Periféricos"
            )
            print(f"✅ Produto atualizado:")
            exibir_json(produto_atualizado)
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    # 5. Filtrar por categoria
    print("\n5. FILTRAR POR CATEGORIA (Eletrônicos)")
    print("-" * 60)
    try:
        eletronicos = cliente.listar_produtos(categoria="Eletrônicos", limit=5)
        print(f"✅ Produtos encontrados: {len(eletronicos)}")
        for p in eletronicos:
            print(f"   - {p['nome']} ({p['categoria']}) - R$ {p['preco']}")
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    # 6. Obter estatísticas
    print("\n6. ESTATÍSTICAS")
    print("-" * 60)
    try:
        stats = cliente.obter_estatisticas()
        print(f"✅ Estatísticas da API:")
        exibir_json(stats)
    except Exception as e:
        print(f"❌ Erro: {e}")
    
    # 7. Deletar produto
    if novo_id:
        print("\n7. DELETAR PRODUTO")
        print("-" * 60)
        try:
            deletado = cliente.deletar_produto(novo_id)
            if deletado:
                print(f"✅ Produto {novo_id} deletado com sucesso")
            else:
                print(f"❌ Falha ao deletar produto")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    print("\n" + "=" * 60)
    print("TESTE FINALIZADO")
    print("=" * 60)


if __name__ == "__main__":
    try:
        print("\n⏳ Aguardando conexão com a API...")
        # Teste de conexão
        response = requests.get(f"{BASE_URL}/")
        print("✅ Conexão estabelecida com sucesso!\n")
        
        # Executa testes
        teste_completo()
        
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar à API.")
        print(f"   Certifique-se de que o servidor está rodando em {BASE_URL}")
        print("   Execute: python main.py")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
