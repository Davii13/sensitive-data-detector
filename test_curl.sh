#!/bin/bash

# Script de testes com CURL
# Use em Git Bash, WSL ou terminal Linux/Mac

API_URL="http://localhost:8000"

echo "════════════════════════════════════════════════════════"
echo "  🧪 TESTES DA API COM CURL"
echo "════════════════════════════════════════════════════════"

# 1. Health Check
echo ""
echo "1️⃣  TESTE DE HEALTH CHECK"
echo "────────────────────────────────────────────────────────"
curl -X GET "$API_URL/health" | jq .

# 2. Root
echo ""
echo "2️⃣  TESTE DE ROOT"
echo "────────────────────────────────────────────────────────"
curl -X GET "$API_URL/" | jq .

# 3. Test with a local image (if it exists)
if [ -f "sample.jpg" ]; then
    echo ""
    echo "3️⃣  TESTE COM IMAGEM (sample.jpg)"
    echo "────────────────────────────────────────────────────────"
    curl -X POST "$API_URL/analyze" \
      -F "file=@sample.jpg" | jq .
fi

# 4. Test with invalid file type
echo ""
echo "4️⃣  TESTE COM ARQUIVO INVÁLIDO"
echo "────────────────────────────────────────────────────────"
echo "Texto de teste" > test.txt
curl -X POST "$API_URL/analyze" \
  -F "file=@test.txt" | jq .
rm test.txt

echo ""
echo "════════════════════════════════════════════════════════"
echo "✅ TESTES CONCLUÍDOS"
echo "════════════════════════════════════════════════════════"
