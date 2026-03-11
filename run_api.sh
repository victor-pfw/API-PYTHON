#!/bin/bash
# Script para iniciar a API FastAPI
# Use: bash run_api.sh (Linux/Mac) ou execute no PowerShell (Windows)

echo "================================"
echo "Iniciando API de Produtos"
echo "================================"

# Verificar se o Python está instalado
if ! command -v python &> /dev/null
then
    echo "❌ Python não encontrado. Por favor, instale o Python 3.8+"
    exit 1
fi

# Verificar se as dependências estão instaladas
echo "📦 Verificando dependências..."

if ! python -c "import fastapi" &> /dev/null
then
    echo "⏳ Instalando dependências..."
    pip install -r requirements.txt
else
    echo "✅ Dependências já estão instaladas"
fi

# Iniciar a API
echo ""
echo "================================"
echo "🚀 Iniciando servidor..."
echo "================================"
echo ""
echo "📍 A API estará disponível em: http://localhost:8000"
echo "📚 Documentação Swagger em: http://localhost:8000/docs"
echo "📋 Documentação ReDoc em: http://localhost:8000/redoc"
echo ""
echo "Pressione Ctrl+C para parar"
echo ""

python main.py
