@echo off
echo Starting VaultMind...

if not exist .env copy .env.example .env

docker compose up -d

echo Waiting for Ollama to be ready...
:wait_loop
curl -s http://localhost:11434 >nul 2>&1
if %errorlevel% neq 0 (
  timeout /t 2 /nobreak >nul
  goto wait_loop
)

echo Pulling language models (first run may take a few minutes)...
docker exec vaultmind-ollama ollama pull mistral:instruct
docker exec vaultmind-ollama ollama pull nomic-embed-text

echo.
echo VaultMind is running at http://localhost:8501
echo n8n workflows editor at http://localhost:5678
echo.

start http://localhost:8501
