from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn
import os
from dotenv import load_dotenv

from app.detectors.image_analyzer import ImageAnalyzer
from app.models.responses import AnalysisResponse

load_dotenv()

app = FastAPI(
    title="🔍 Detector de Dados Sensíveis em Imagens",
    description="API inteligente para detectar dados sensíveis (CPF, CNPJ, cartão, etc) e conteúdo impróprio (violência, sangue, conteúdo adulto) em imagens usando OCR e análise de IA",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

analyzer = ImageAnalyzer()


@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>🔍 Detector de Dados Sensíveis</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            .container {
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                padding: 50px;
                max-width: 700px;
                width: 100%;
            }
            h1 {
                color: #333;
                margin-bottom: 10px;
                text-align: center;
                font-size: 2.5em;
            }
            .subtitle {
                color: #666;
                text-align: center;
                margin-bottom: 40px;
                font-size: 1.1em;
            }
            .feature {
                background: #f8f9fa;
                padding: 20px;
                border-radius: 10px;
                margin-bottom: 15px;
                border-left: 4px solid #667eea;
            }
            .feature h3 {
                color: #667eea;
                margin-bottom: 8px;
                display: flex;
                align-items: center;
                gap: 10px;
            }
            .feature p {
                color: #555;
                font-size: 0.95em;
                line-height: 1.5;
            }
            .buttons {
                display: flex;
                gap: 15px;
                margin-top: 40px;
                flex-wrap: wrap;
            }
            .btn {
                flex: 1;
                min-width: 150px;
                padding: 15px 30px;
                border: none;
                border-radius: 10px;
                font-size: 1em;
                cursor: pointer;
                transition: all 0.3s;
                text-decoration: none;
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 10px;
                font-weight: 600;
            }
            .btn-primary {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            .btn-primary:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
            }
            .btn-secondary {
                background: #f0f0f0;
                color: #333;
            }
            .btn-secondary:hover {
                background: #e0e0e0;
            }
            .stats {
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 20px;
                margin-top: 30px;
            }
            .stat-box {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }
            .stat-number {
                font-size: 2em;
                font-weight: bold;
                margin-bottom: 5px;
            }
            .stat-label {
                font-size: 0.9em;
                opacity: 0.9;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔍 Detector de Dados Sensíveis</h1>
            <p class="subtitle">API inteligente para proteger suas imagens</p>

            <div class="feature">
                <h3>🆔 Dados Sensíveis Detectados</h3>
                <p>CPF • CNPJ • RG • Cartão de Crédito • Email • Telefone</p>
            </div>

            <div class="feature">
                <h3>⚠️ Conteúdo Impróprio Detectado</h3>
                <p>Violência • Sangue • Conteúdo Adulto • Conteúdo Explícito</p>
            </div>

            <div class="feature">
                <h3>📊 Análise Inteligente</h3>
                <p>OCR + Padrões de Regex + Heurísticas de cores para máxima precisão</p>
            </div>

            <div class="stats">
                <div class="stat-box">
                    <div class="stat-number">6+</div>
                    <div class="stat-label">Tipos de Dados</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number">4</div>
                    <div class="stat-label">Categorias</div>
                </div>
            </div>

            <div class="buttons">
                <a href="/docs" class="btn btn-primary">
                    📚 Testar API (Swagger)
                </a>
                <a href="/redoc" class="btn btn-secondary">
                    📖 Documentação (ReDoc)
                </a>
            </div>
        </div>
    </body>
    </html>
    """


@app.get("/saude", tags=["Sistema"])
async def verificar_saude():
    """
    ✅ **Verifica o status da API**

    Retorna se a API está funcionando corretamente.
    """
    return {
        "status": "✅ Saudável",
        "api": "🔍 Detector de Dados Sensíveis",
        "versao": "1.0.0",
        "ready": True
    }


@app.get("/health", tags=["Sistema"], include_in_schema=False)
async def health_check():
    """Alias em inglês para /saude"""
    return {"status": "healthy", "ready": True}


@app.post("/analisar", response_model=AnalysisResponse, tags=["Análise"])
async def analisar_imagem(file: UploadFile = File(..., description="Arquivo de imagem para análise (JPEG ou PNG)")):
    """
    🔍 **Analisa uma imagem para detectar dados sensíveis e conteúdo impróprio**

    ### O que é detectado:

    **Dados Sensíveis:**
    - 🆔 CPF - Cadastro de Pessoa Física
    - 🏢 CNPJ - Cadastro de Pessoa Jurídica
    - 🪪 RG - Registro Geral (Identidade)
    - 💳 Cartão de Crédito
    - 📧 Email
    - 📱 Telefone

    **Conteúdo Impróprio:**
    - ⚔️ Violência
    - 🩸 Sangue
    - 🔞 Conteúdo Adulto
    - 🚫 Conteúdo Explícito

    ### Retorna:
    - ✅ Nível de risco (baixo, médio, alto)
    - 📊 Confiança da detecção (0-1)
    - 📝 Resumo dos achados
    - ⏰ Timestamp da análise
    """
    try:
        # Validar tipo de arquivo
        if file.content_type not in ["image/jpeg", "image/png", "image/jpg"]:
            raise HTTPException(
                status_code=400,
                detail="❌ Apenas imagens JPEG e PNG são suportadas"
            )

        # Ler arquivo
        contents = await file.read()

        # Analisar imagem
        result = analyzer.analyze(contents, file.filename)

        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"❌ Erro ao processar imagem: {str(e)}")


@app.post("/analyze", response_model=AnalysisResponse, tags=["Análise"], include_in_schema=False)
async def analyze_image(file: UploadFile = File(...)):
    """Alias em inglês para /analisar (use /analisar)"""
    try:
        if file.content_type not in ["image/jpeg", "image/png", "image/jpg"]:
            raise HTTPException(status_code=400, detail="Apenas imagens JPEG e PNG são suportadas")
        contents = await file.read()
        result = analyzer.analyze(contents, file.filename)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar imagem: {str(e)}")


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
