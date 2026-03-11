# 🚀 GUIA RÁPIDO - API DE PRODUTOS COM FASTAPI

## ⏱️ 5 Minutos para Começar

### Passo 1: Instalar Dependências (1 minuto)

**Windows (PowerShell):**
```powershell
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
pip install -r requirements.txt
```

---

### Passo 2: Iniciar o Servidor (30 segundos)

**Windows:**
- Duplo clique em `run_api.bat`, OU
- Execute em PowerShell/CMD:
  ```
  python main.py
  ```

**Linux/Mac:**
- Execute em terminal:
  ```bash
  bash run_api.sh
  # ou
  python main.py
  ```

A API estará ativa em: **http://localhost:8000**

---

### Passo 3: Acessar a API (30 segundos)

✅ **Teste rápido com seu navegador:**
- Swagger UI: http://localhost:8000/docs (Interface interativa completa!)
- ReDoc: http://localhost:8000/redoc

✅ **Ou use o Python:**
```bash
python teste_api.py
```

---

## 📖 Operações Básicas Rápidas

### Lista todos os produtos
```bash
curl http://localhost:8000/produtos
```

### Criar um produto
```bash
curl -X POST http://localhost:8000/produtos \
  -H "Content-Type: application/json" \
  -d '{"nome":"Teclado","preco":250,"quantidade":10,"categoria":"Periféricos"}'
```

### Atualizar um produto (ID 1)
```bash
curl -X PUT http://localhost:8000/produtos/1 \
  -H "Content-Type: application/json" \
  -d '{"nome":"Teclado Gamer","preco":350,"quantidade":8,"categoria":"Periféricos"}'
```

### Deletar um produto (ID 1)
```bash
curl -X DELETE http://localhost:8000/produtos/1
```

---

## 📁 Arquivos do Projeto

| Arquivo | Descrição |
|---------|-----------|
| **main.py** | API FastAPI principal com todos os endpoints |
| **requirements.txt** | Dependências do projeto |
| **teste_api.py** | Script Python para testar toda a API |
| **exemplos_requisicoes.http** | Exemplos HTTP para Postman/REST Client |
| **run_api.bat** | Script para iniciar no Windows |
| **run_api.sh** | Script para iniciar no Linux/Mac |
| **README_API.md** | Documentação completa |

---

## 🎯 Endpoints Disponíveis

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| **GET** | `/produtos` | Lista todos os produtos |
| **GET** | `/produtos/{id}` | Obtém um produto específico |
| **POST** | `/produtos` | Cria um novo produto |
| **PUT** | `/produtos/{id}` | Atualiza um produto |
| **DELETE** | `/produtos/{id}` | Deleta um produto |
| **GET** | `/produtos/stats/resumo` | Estatísticas dos produtos |

---

## 💡 Exemplo Completo em Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Listar
r = requests.get(f"{BASE_URL}/produtos")
print(r.json())

# Criar
novo = {
    "nome": "Monitor",
    "preco": 800.00,
    "quantidade": 5,
    "categoria": "Periféricos"
}
r = requests.post(f"{BASE_URL}/produtos", json=novo)
print(r.json())

# Atualizar
atualizado = {
    "nome": "Monitor Gamer",
    "preco": 1200.00,
    "quantidade": 3,
    "categoria": "Periféricos"
}
r = requests.put(f"{BASE_URL}/produtos/1", json=atualizado)
print(r.json())

# Deletar
r = requests.delete(f"{BASE_URL}/produtos/1")
print(f"Deletado: {r.status_code == 204}")
```

---

## 🐛 Solução de Problemas

### ❌ "Port 8000 is already in use"
A porta 8000 está sendo usada. Altere em `main.py`:
```python
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)  # Mude para 8001
```

### ❌ "ModuleNotFoundError: No module named 'fastapi'"
Instale as dependências:
```bash
pip install -r requirements.txt
```

### ❌ Erro de conexão
1. Certifique-se que o servidor está rodando (`python main.py`)
2. Verifique se a URL está correta: `http://localhost:8000`
3. Verifique se a porta 8000 está aberta

---

## 🚀 Próximas Etapas

Quer expandir? Veja as ideias em README_API.md

---

**Pronto! Sua API FastAPI está funcionando! 🎉**

Dúvidas? Consulte a documentação interativa em: **http://localhost:8000/docs**
