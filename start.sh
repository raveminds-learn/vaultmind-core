#!/bin/bash

echo "Starting VaultMind..."

cp -n .env.example .env 2>/dev/null || true

docker compose up -d

echo "Waiting for Ollama to be ready..."
until curl -s http://localhost:11434 > /dev/null 2>&1; do
  sleep 2
done

echo "Pulling language models (first run may take a few minutes)..."
docker exec vaultmind-ollama ollama pull mistral:instruct
docker exec vaultmind-ollama ollama pull nomic-embed-text

echo ""
echo "VaultMind is running at http://localhost:8501"
echo "n8n workflows editor at http://localhost:5678"
echo ""

if command -v open &> /dev/null; then
  open http://localhost:8501
elif command -v xdg-open &> /dev/null; then
  xdg-open http://localhost:8501
fi
