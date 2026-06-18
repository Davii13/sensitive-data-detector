# 🧪 Guia Completo de Testes

## Pré-requisitos

1. **API em execução:**
   ```bash
   python main.py
   ```
   A API estará em: `http://localhost:8000`

2. **Dependências instaladas:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 📋 Opção 1: Usar Swagger UI (Interface Gráfica) ⭐ RECOMENDADO

### Mais fácil e visual!

1. Abra no navegador: **http://localhost:8000/docs**
2. Clique em "Try it out" no endpoint `/analyze`
3. Clique em "Choose File" e selecione uma imagem
4. Clique em "Execute"
5. Veja a resposta em JSON

**Vantagens:**
- ✅ Interface amigável
- ✅ Documentação interativa
- ✅ Fácil de usar
- ✅ Sem instalar ferramentas extras

---

## 🐍 Opção 2: Testar com Python Script

### Passo 1: Criar imagens de teste

```bash
python create_test_images.py
```

Isso cria 7 imagens de teste:
- `test_cpf.png` - Com CPF
- `test_multiple_data.png` - Com vários dados
- `test_cnpj.png` - Com CNPJ
- `test_rg.png` - Com RG
- `test_clean.png` - Sem dados sensíveis
- `test_red_image.png` - Para testar detecção de violência
- `test_skin_tones.png` - Para testar conteúdo adulto

### Passo 2: Executar testes automáticos

```bash
python test_api.py
```

Isso executará:
1. ✅ Health check
2. ✅ Teste raiz
3. ✅ Teste com imagem criada (CPF e telefone)
4. ✅ Teste com arquivo inválido
5. ✅ Teste sem arquivo
6. ✅ Teste com imagem de amostra (se existir)

**Output esperado:**
```
============================================================
  🧪 TESTE COMPLETO DA API DE DETECÇÃO DE DADOS SENSÍVEIS
============================================================

============================================================
  1️⃣ TESTE DE HEALTH CHECK
============================================================
Status Code: 200
Resposta: {
  "status": "healthy"
}
✅ Health check OK!
```

---

## 💻 Opção 3: Testar com cURL (Terminal)

### Teste de Health Check:
```bash
curl -X GET "http://localhost:8000/health"
```

**Resposta esperada:**
```json
{
  "status": "healthy"
}
```

### Teste com Imagem:
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@test_cpf.png"
```

**Resposta esperada:**
```json
{
  "success": true,
  "filename": "test_cpf.png",
  "risk_level": "high",
  "has_sensitive_data": true,
  "has_inappropriate_content": false,
  "sensitive_data": [
    {
      "type": "cpf",
      "value": "123.456.789-00",
      "confidence": 0.95,
      "location": "Detectado no texto extraído"
    }
  ],
  "inappropriate_content": [
    {
      "category": "violence",
      "confidence": 0.0,
      "detected": false
    },
    {
      "category": "blood",
      "confidence": 0.0,
      "detected": false
    },
    {
      "category": "adult",
      "confidence": 0.0,
      "detected": false
    },
    {
      "category": "explicit",
      "confidence": 0.0,
      "detected": false
    }
  ],
  "summary": "Detectados dados sensíveis: cpf",
  "timestamp": "2024-01-15T10:30:45.123456"
}
```

---

## 🌐 Opção 4: Testar com Python (Requests)

### Script rápido:

```python
import requests

# Testar health
response = requests.get("http://localhost:8000/health")
print(response.json())

# Testar com imagem
with open("test_cpf.png", "rb") as f:
    files = {"file": f}
    response = requests.post("http://localhost:8000/analyze", files=files)
    result = response.json()
    
    print(f"Nível de risco: {result['risk_level']}")
    print(f"Dados sensíveis: {result['has_sensitive_data']}")
    print(f"Dados encontrados: {result['sensitive_data']}")
```

---

## 🧬 Opção 5: Testar com JavaScript/NodeJS

### Usando Fetch API:

```javascript
// Health check
fetch('http://localhost:8000/health')
  .then(res => res.json())
  .then(data => console.log(data));

// Analisar imagem
const formData = new FormData();
formData.append('file', imageFile);

fetch('http://localhost:8000/analyze', {
  method: 'POST',
  body: formData
})
  .then(res => res.json())
  .then(data => {
    console.log('Risk Level:', data.risk_level);
    console.log('Sensitive Data:', data.sensitive_data);
    console.log('Inappropriate Content:', data.inappropriate_content);
  });
```

### Usando cURL no terminal:
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@test_cpf.png" | jq .
```

---

## 📊 Cenários de Teste

### ✅ Teste 1: CPF Válido

```bash
# Arquivo: test_cpf.png
curl -X POST "http://localhost:8000/analyze" -F "file=@test_cpf.png"
```

**Esperado:**
- ✅ `risk_level`: "high"
- ✅ `has_sensitive_data`: true
- ✅ `sensitive_data[0].type`: "cpf"
- ✅ `sensitive_data[0].confidence`: 0.95

---

### ✅ Teste 2: Múltiplos Dados

```bash
# Arquivo: test_multiple_data.png
curl -X POST "http://localhost:8000/analyze" -F "file=@test_multiple_data.png"
```

**Esperado:**
- ✅ `risk_level`: "high"
- ✅ `has_sensitive_data`: true
- ✅ Encontrar: CPF, Email, Telefone, Cartão

---

### ✅ Teste 3: Sem Dados Sensíveis

```bash
# Arquivo: test_clean.png
curl -X POST "http://localhost:8000/analyze" -F "file=@test_clean.png"
```

**Esperado:**
- ✅ `risk_level`: "low"
- ✅ `has_sensitive_data`: false
- ✅ `sensitive_data`: []

---

### ✅ Teste 4: Imagem com Muito Vermelho

```bash
# Arquivo: test_red_image.png (para testar violência/sangue)
curl -X POST "http://localhost:8000/analyze" -F "file=@test_red_image.png"
```

**Esperado (com heurística):**
- ⚠️ `has_inappropriate_content`: true (possível)
- ⚠️ `inappropriate_content[1].category`: "blood"
- ⚠️ `inappropriate_content[1].detected`: true (se muita cor vermelha)

---

### ✅ Teste 5: Imagem com Tons de Pele

```bash
# Arquivo: test_skin_tones.png (para testar conteúdo adulto)
curl -X POST "http://localhost:8000/analyze" -F "file=@test_skin_tones.png"
```

**Esperado (com heurística):**
- ⚠️ `has_inappropriate_content`: true (possível)
- ⚠️ `inappropriate_content[2].category`: "adult"
- ⚠️ `inappropriate_content[2].detected`: true (se muitos tons de pele)

---

### ❌ Teste 6: Arquivo Inválido

```bash
# Enviar arquivo .txt
curl -X POST "http://localhost:8000/analyze" -F "file=@test.txt"
```

**Esperado:**
- ✅ `status_code`: 400
- ✅ `detail`: "Apenas imagens JPEG e PNG são suportadas"

---

### ❌ Teste 7: Sem Arquivo

```bash
curl -X POST "http://localhost:8000/analyze"
```

**Esperado:**
- ✅ `status_code`: 422
- ✅ Erro de validação (arquivo obrigatório)

---

## 📈 Checklist de Testes

- [ ] Health check retorna status 200
- [ ] Root endpoint funciona
- [ ] Imagem com CPF é detectada corretamente
- [ ] Email é detectado corretamente
- [ ] Telefone é detectado corretamente
- [ ] Cartão de crédito é detectado corretamente
- [ ] CNPJ é detectado corretamente
- [ ] RG é detectado corretamente
- [ ] Confiança é entre 0 e 1
- [ ] Risk level é "low", "medium" ou "high"
- [ ] Arquivo inválido retorna erro 400
- [ ] Imagem sem dados retorna risk_level "low"
- [ ] Timestamp é incluído na resposta
- [ ] Resposta é JSON válido

---

## 🐛 Troubleshooting

### Erro: "Connection refused"
```
❌ Não consegue conectar à API
```
**Solução:**
```bash
# Verifique se a API está rodando
python main.py

# Verifique a porta 8000
netstat -ano | findstr :8000  # Windows
lsof -i :8000                  # Mac/Linux
```

---

### Erro: "Module not found: pytesseract"
```
❌ ModuleNotFoundError: No module named 'pytesseract'
```
**Solução:**
```bash
# Instale as dependências
pip install -r requirements.txt

# Instale Tesseract OCR
# Windows: https://github.com/UB-Mannheim/tesseract/wiki
# Mac: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr
```

---

### Erro: "Failed to extract text"
```
❌ Tesseract não conseguiu ler a imagem
```
**Solução:**
- Use imagens com texto legível
- Tente aumentar o contraste
- Use formatos JPEG ou PNG
- Verifique se Tesseract está instalado

---

### Erro: "Google Vision não disponível"
```
⚠️ Google Vision API não configurada (OK, usa heurística)
```
**Solução (opcional):**
1. Configure credenciais do Google Cloud
2. Defina `GOOGLE_APPLICATION_CREDENTIALS`
3. Para melhor detecção de conteúdo impróprio

---

## 📚 Documentação Interativa

Acesse: **http://localhost:8000/docs**

Você verá:
- ✅ Documentação interativa (Swagger UI)
- ✅ Descrição de cada endpoint
- ✅ Modelos de request/response
- ✅ Botão "Try it out" para testar
- ✅ Exemplo de resposta esperada

---

## 🚀 Próximos Passos

1. ✅ Teste todos os cenários acima
2. ✅ Implemente autenticação (se necessário)
3. ✅ Configure logging
4. ✅ Adicione cache de resultados
5. ✅ Implante em produção

---

## 💡 Dicas

1. **Para testar com suas próprias imagens:**
   ```bash
   python test_api.py
   # Ou manualmente:
   curl -X POST "http://localhost:8000/analyze" -F "file=@sua_imagem.jpg"
   ```

2. **Para ver logs detalhados:**
   ```bash
   # No terminal rodando main.py, você verá os logs
   # INFO:     Application startup complete
   ```

3. **Para resetar e testar novamente:**
   - Pare a API (Ctrl+C)
   - Limpe imagens de teste: `del test_*.png`
   - Recrie as imagens: `python create_test_images.py`
   - Reinicie a API: `python main.py`

---

Dúvidas? Verifique o README.md! 📖
