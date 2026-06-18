# 🔍 Google Vision API - Guia Completo

## O que é Google Vision API?

### Definição Simples:
Google Vision é um **serviço de IA em nuvem** que analisa imagens e extrai informações usando **Deep Learning**.

É como um olho artificial muito inteligente que consegue:
- 👁️ Reconhecer objetos
- 🧠 Entender conteúdo
- 🚨 Detectar conteúdo inapropriado
- 📝 Ler texto
- 😊 Detectar rostos
- 🏷️ Etiquetar imagens

---

## Como Funciona?

### Arquitetura:

```
┌─────────────────────────────────────────────────────┐
│ SUA API (FastAPI)                                   │
│                                                     │
│  1. Usuário envia imagem                           │
│  2. Código envia para Google                       │
└──────────────────┬──────────────────────────────────┘
                   │
                   │ Internet
                   │ (HTTPS seguro)
                   ▼
┌─────────────────────────────────────────────────────┐
│ GOOGLE VISION API (Nuvem)                           │
│                                                     │
│  • Máquinas muito poderosas                        │
│  • Modelos de IA treinados                         │
│  • Processamento rápido                            │
│  • Análise completa                                │
└──────────────────┬──────────────────────────────────┘
                   │
                   │ Resultado (JSON)
                   │
                   ▼
┌─────────────────────────────────────────────────────┐
│ SUA API                                             │
│                                                     │
│  3. Recebe resposta                                │
│  4. Retorna para usuário                           │
└─────────────────────────────────────────────────────┘
```

### Exemplo Real:

```python
# Sua API faz isto:
from google.cloud import vision

client = vision.ImageAnnotatorClient()
image = vision.Image(content=image_bytes)

# Google Vision faz isto:
response = client.safe_search_detection(image=image)
# IA analisa a imagem nos servidores do Google

# Você recebe isto:
print(response.safe_search_annotation.blood)  # 5 (VERY_LIKELY)
```

---

## Funcionalidades Principais

### 1. Safe Search Detection (O que usamos)
Detecta:
- 🔴 **Violência** - Cenas de brigas, acidentes
- 🩸 **Sangue** - Sangue visível
- 🔞 **Conteúdo Adulto** - Conteúdo sexual
- 🔞 **Explícito** - Pornografia

**Retorna:** Likelihood (0-5) para cada categoria

### 2. Object Detection
Detecta objetos na imagem:
- Documento
- Cartão de crédito
- Rosto
- etc.

### 3. OCR (Optical Character Recognition)
Extrai texto da imagem:
```python
response = client.text_detection(image=image)
texts = response.text_annotations
# Retorna: "CPF: 123.456.789-00"
```

### 4. Face Detection
Detecta rostos:
- Coordenadas
- Emoção
- Confiança

### 5. Label Detection
Etiqueta o conteúdo:
```python
response = client.label_detection(image=image)
# Retorna: ["pessoa", "braço", "sangue", "ferimento"]
```

---

## Plano de Preços

### Google Cloud Vision

| Funcionalidade | Preço |
|---|---|
| Safe Search Detection | $0.50 / 1000 requisições |
| Text Detection | $1.50 / 1000 requisições |
| Object Detection | $0.10 / 1000 requisições |
| Face Detection | $0.75 / 1000 requisições |
| Label Detection | $0.60 / 1000 requisições |

### Limite Gratuito:

```
✅ 1000 requisições/mês GRÁTIS
   (Safe Search Detection)

Depois:
├─ 1.000 - 10.000: $0.50 / 1000
├─ 10.000 - 100.000: $0.40 / 1000
├─ 100.000 - 500.000: $0.30 / 1000
└─ 500.000+: $0.10 / 1000
```

**Exemplo:**
- 10.000 imagens/mês = ~$4.50
- 100.000 imagens/mês = ~$30
- 1.000.000 imagens/mês = ~$300

---

## ✅ Passo a Passo: Configuração Completa

### PASSO 1: Criar Conta Google Cloud

1. Acesse: https://console.cloud.google.com/
2. Faça login com sua conta Google
3. Se não tem, crie uma (grátis)

```
Se está criando conta nova:
├─ Google pedirá número de cartão (não cobrará por enquanto)
├─ Você tem $300 de crédito grátis para 90 dias
└─ Limite gratuito de 1000 imagens/mês depois
```

**Clique em "Create Project":**

![Passo 1](https://imgur.com/ABC123.png)

---

### PASSO 2: Criar um Novo Projeto

1. No console, clique: **"Create Project"**

```
Nome do Projeto: FastAPI Image Detector
│
├─ Organization: (deixe em branco se não tiver)
├─ Location: (deixe padrão)
└─ CREATE
```

**Aguarde criar (pode levar 1-2 minutos)**

---

### PASSO 3: Ativar Cloud Vision API

1. Na barra de busca (topo), procure: **"Cloud Vision API"**

```
Resultado: Cloud Vision API
│
├─ Descrição: Detects features in images
├─ Status: (Desativado)
└─ [ENABLE] ← Clique aqui
```

**Aguarde ativar (pode levar 30 segundos)**

Deve aparecer:
```
✅ API is enabled
```

---

### PASSO 4: Criar Chave de Serviço

Agora você precisa de **credenciais** para sua API acessar Google Vision.

1. No menu esquerdo, clique: **"Credentials"** (Credenciais)

2. Clique: **"+ Create Credentials"**

3. Escolha: **"Service Account"**

```
Service account details:
├─ Service account name: fastapi-vision
├─ Service account ID: (preenchido automaticamente)
├─ Description: FastAPI Image Detector Service
└─ [CREATE AND CONTINUE]
```

4. **Conceder Permissões:**

```
Grant this service account access to project:
├─ Role: Cloud Vision API User
│  └─ (procure por "Vision" e selecione)
└─ [CONTINUE]
```

5. **Criar Chave:**

```
Create key:
├─ Key type: JSON ← IMPORTANTE!
└─ [CREATE]
```

**Uma chave será baixada automaticamente!**

```
Arquivo baixado: [seu-projeto-123abc-456def.json]
```

---

### PASSO 5: Salvar a Chave (Arquivo JSON)

1. **Encontre o arquivo baixado** (geralmente em Downloads)

Conteúdo do arquivo será algo como:

```json
{
  "type": "service_account",
  "project_id": "fastapi-vision-123456",
  "private_key_id": "abc123def456",
  "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
  "client_email": "fastapi-vision@fastapi-vision-123456.iam.gserviceaccount.com",
  "client_id": "123456789",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/fastapi-vision%40..."
}
```

2. **Mova para seu projeto FastAPI:**

```
Origem: C:\Users\davin\Downloads\[seu-arquivo].json
Destino: C:\Users\davin\Desktop\fast api\credentials.json
```

**IMPORTANTE:** Nunca compartilhe esse arquivo! É como uma senha!

---

### PASSO 6: Configurar Variável de Ambiente

Você precisa dizer ao Python onde está o arquivo de credenciais.

#### Opção A: Variável de Ambiente (Recomendado)

**Windows PowerShell:**

```powershell
# Defina a variável
$env:GOOGLE_APPLICATION_CREDENTIALS = "C:\Users\davin\Desktop\fast api\credentials.json"

# Verifique se funcionou
$env:GOOGLE_APPLICATION_CREDENTIALS
# Deve mostrar: C:\Users\davin\Desktop\fast api\credentials.json

# Agora rode a API
python main.py
```

**Windows CMD:**

```cmd
set GOOGLE_APPLICATION_CREDENTIALS=C:\Users\davin\Desktop\fast api\credentials.json
python main.py
```

**Windows (Permanente - adicionar ao sistema):**

1. Pressione `Win + X` → "System"
2. "Advanced system settings"
3. "Environment Variables"
4. "New" (sob "User variables")

```
Variable name: GOOGLE_APPLICATION_CREDENTIALS
Variable value: C:\Users\davin\Desktop\fast api\credentials.json
```

5. OK, OK, OK
6. **Reinicie o terminal**

#### Opção B: Arquivo .env

Edite `.env`:

```bash
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\davin\Desktop\fast api\credentials.json
```

E no código (já está em `main.py`):

```python
from dotenv import load_dotenv
import os

load_dotenv()
# Já lê a variável automaticamente!
```

---

### PASSO 7: Instalar Dependência

```bash
pip install google-cloud-vision
```

---

### PASSO 8: Testar

1. **Reinicie a API:**

```bash
# Mate a anterior (Ctrl+C)
# Depois:
python main.py
```

2. **Verifique se Google Vision está ativo:**

No output deve aparecer algo como:

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

3. **Teste com uma imagem:**

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@sangue.jpg"
```

4. **Veja o resultado:**

```json
{
  "blood": {
    "confidence": 0.95,  // ✅ MUITO MELHOR!
    "detected": true      // ✅ DETECTOU!
  }
}
```

---

## 🧪 Teste Completo

### Teste 1: Verificar se Google Vision está funcionando

```python
# arquivo: test_google_vision.py

from google.cloud import vision
import os

# Verificar se credenciais estão configuradas
creds_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
print(f"Credenciais: {creds_path}")
print(f"Arquivo existe: {os.path.exists(creds_path) if creds_path else False}")

# Tentar conectar
try:
    client = vision.ImageAnnotatorClient()
    print("✅ Google Vision conectado com sucesso!")
except Exception as e:
    print(f"❌ Erro ao conectar: {e}")
```

**Executar:**
```bash
python test_google_vision.py
```

**Resultado esperado:**
```
Credenciais: C:\Users\davin\Desktop\fast api\credentials.json
Arquivo existe: True
✅ Google Vision conectado com sucesso!
```

---

### Teste 2: Analisar Imagem Real

```bash
# Terminal 1 - API rodando
python main.py

# Terminal 2 - Testar
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@sangue.jpg"
```

**Resultado esperado:**
```json
{
  "success": true,
  "filename": "sangue.jpg",
  "risk_level": "high",
  "has_inappropriate_content": true,
  "inappropriate_content": [
    {
      "category": "violence",
      "confidence": 0.1,
      "detected": false
    },
    {
      "category": "blood",
      "confidence": 0.95,  // ✅ AGORA DETECTA!
      "detected": true      // ✅ CORRETAMENTE!
    },
    {
      "category": "adult",
      "confidence": 0.2,
      "detected": false
    },
    {
      "category": "explicit",
      "confidence": 0.0,
      "detected": false
    }
  ],
  "summary": "Conteúdo impróprio detectado: blood",
  "timestamp": "2026-06-18T12:00:00"
}
```

---

## ⚠️ Troubleshooting

### Erro 1: "GOOGLE_APPLICATION_CREDENTIALS not set"

```
❌ ERROR: Could not automatically determine credentials.
```

**Solução:**

```bash
# Verifique se a variável está configurada
echo $env:GOOGLE_APPLICATION_CREDENTIALS  # PowerShell
echo %GOOGLE_APPLICATION_CREDENTIALS%    # CMD

# Se não aparecer, configure novamente:
$env:GOOGLE_APPLICATION_CREDENTIALS = "C:\caminho\correto\credentials.json"
```

---

### Erro 2: "File not found"

```
❌ Credenciais arquivo não encontrado
```

**Solução:**

1. Verifique o caminho do arquivo:
```bash
dir "C:\Users\davin\Desktop\fast api\credentials.json"
```

2. Se não existir, baixe novamente:
   - Google Cloud Console
   - Credentials
   - Service Account
   - Create Key (JSON)

---

### Erro 3: "Invalid service account"

```
❌ Invalid service account credentials
```

**Solução:**

1. Verifique se a chave está ativa:
   - Google Cloud Console
   - Service Accounts
   - Procure "fastapi-vision"
   - Keys
   - Se estiver com X vermelho, delete e crie nova

2. Verifique permissões:
   - IAM & Admin
   - Selecione a conta de serviço
   - Confirme que tem "Cloud Vision API User"

---

### Erro 4: "Permission denied"

```
❌ Permission 'vision.images.analyzeByteContent' denied
```

**Solução:**

1. Vá para: IAM & Admin → Roles
2. Procure: "Cloud Vision API User"
3. Confirme que a service account tem essa role

---

### Erro 5: "Quota exceeded"

```
❌ Exceeded quota for quota metric 'vision.googleapis.com/safe_search_detection_requests'
```

**Solução:**

Você ultrapassou 1000 requisições grátis do mês.

Opções:
1. Aguarde o próximo mês (reset automático)
2. Ative billing para continuar usando
3. Implemente cache para evitar requisições duplicadas

---

## 💰 Monitorar Uso

1. Acesse: Google Cloud Console
2. Vá para: **"Billing"**
3. Veja quanto está usando
4. Configure alertas se necessário

---

## 🔒 Segurança

### Nunca:
- ❌ Commite `credentials.json` no Git
- ❌ Compartilhe o arquivo com ninguém
- ❌ Coloque em repositório público

### Sempre:
- ✅ Adicione `credentials.json` ao `.gitignore`
- ✅ Guarde em local seguro
- ✅ Regenere chave se vazada

**Adicione ao .gitignore:**
```
credentials.json
*-key.json
```

---

## 📊 Resumo da Configuração

| Passo | Ação | Status |
|-------|------|--------|
| 1 | Criar conta Google Cloud | ✅ |
| 2 | Criar projeto | ✅ |
| 3 | Ativar Cloud Vision API | ✅ |
| 4 | Criar Service Account | ✅ |
| 5 | Gerar chave JSON | ✅ |
| 6 | Salvar `credentials.json` | ✅ |
| 7 | Configurar variável de ambiente | ✅ |
| 8 | Instalar `google-cloud-vision` | ✅ |
| 9 | Testar conexão | ✅ |
| 10 | Testar com imagem real | ✅ |

---

## ✅ Checklist Final

- [ ] Arquivo `credentials.json` existe
- [ ] Variável `GOOGLE_APPLICATION_CREDENTIALS` configurada
- [ ] Comando `echo $env:GOOGLE_APPLICATION_CREDENTIALS` mostra caminho
- [ ] API rodando sem erros
- [ ] Teste de conexão passou
- [ ] Imagem de sangue foi detectada corretamente
- [ ] `credentials.json` está em `.gitignore`

---

## 🚀 Próximos Passos

1. ✅ Seguir passo a passo acima
2. ✅ Testar com imagens reais
3. ✅ Monitorar uso e billing
4. ✅ Implementar cache (opcional)
5. ✅ Deplorar em produção

---

## 📞 Suporte

Se tiver problemas:

1. **Documentação oficial:** https://cloud.google.com/vision/docs
2. **Exemplos:** https://github.com/googleapis/python-vision
3. **Stack Overflow:** Tag `google-cloud-vision`
4. **Google Cloud Support:** https://cloud.google.com/support

---

Pronto para começar? 🚀
