@echo off
REM Script para iniciar a API FastAPI no Windows
REM Uso: Duplo clique ou execute no PowerShell/CMD

echo ================================
echo Iniciando API de Produtos
echo ================================
echo.

REM Verificar se o Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado. Por favor, instale o Python 3.8+
    pause
    exit /b 1
)

REM Verificar se as dependências estão instaladas
echo Verificando dependencias...
python -c "import fastapi" >nul 2>&1
if errorlevel 1 (
    echo Instalando dependencias...
    pip install -r requirements.txt
) else (
    echo [OK] Dependencias ja estao instaladas
)

REM Iniciar a API
echo.
echo ================================
echo Iniciando servidor...
echo ================================
echo.
echo A API estara disponivel em: http://localhost:8000
echo Documentacao Swagger em: http://localhost:8000/docs
echo Documentacao ReDoc em: http://localhost:8000/redoc
echo.
echo Pressione Ctrl+C para parar
echo.

python main.py
pause
