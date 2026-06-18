"""
Script para testar a API de detecção de dados sensíveis
Execute: python test_api.py
"""

import requests
import json
from pathlib import Path

# URL da API
API_URL = "http://localhost:8000"

def print_section(title):
    """Imprime um título de seção"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)


def test_health():
    """Testa o endpoint de health check"""
    print_section("1️⃣ TESTE DE HEALTH CHECK")

    try:
        response = requests.get(f"{API_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}")

        if response.status_code == 200:
            print("✅ Health check OK!")
        else:
            print("❌ Erro no health check")
    except Exception as e:
        print(f"❌ Erro ao conectar: {str(e)}")
        print("   Verifique se a API está rodando: python main.py")


def test_root():
    """Testa o endpoint raiz"""
    print_section("2️⃣ TESTE DE ROOT")

    try:
        response = requests.get(f"{API_URL}/")
        print(f"Status Code: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"❌ Erro: {str(e)}")


def test_with_image(image_path):
    """
    Testa o endpoint de análise com uma imagem real

    Args:
        image_path: caminho para a imagem
    """
    print_section(f"3️⃣ TESTE COM IMAGEM: {Path(image_path).name}")

    if not Path(image_path).exists():
        print(f"❌ Arquivo não encontrado: {image_path}")
        return

    try:
        with open(image_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{API_URL}/analyze", files=files)

        print(f"Status Code: {response.status_code}")
        print(f"\nResposta:\n")
        result = response.json()
        print(json.dumps(result, indent=2, ensure_ascii=False))

        # Análise da resposta
        print_analysis(result)

    except Exception as e:
        print(f"❌ Erro: {str(e)}")


def print_analysis(result):
    """Analisa e exibe o resultado de forma amigável"""
    print("\n" + "-"*60)
    print("📊 ANÁLISE DOS RESULTADOS:")
    print("-"*60)

    if result.get('success'):
        print(f"✅ Análise realizada com sucesso")
        print(f"📄 Arquivo: {result.get('filename')}")
        print(f"⚠️  Nível de Risco: {result.get('risk_level').upper()}")

        # Dados sensíveis
        if result.get('has_sensitive_data'):
            print(f"\n🔴 DADOS SENSÍVEIS ENCONTRADOS:")
            for data in result.get('sensitive_data', []):
                print(f"   • Tipo: {data['type'].upper()}")
                print(f"     Valor: {data['value']}")
                print(f"     Confiança: {data['confidence']*100:.0f}%")
        else:
            print(f"\n🟢 Nenhum dado sensível encontrado")

        # Conteúdo impróprio
        if result.get('has_inappropriate_content'):
            print(f"\n🔴 CONTEÚDO IMPRÓPRIO DETECTADO:")
            for content in result.get('inappropriate_content', []):
                if content['detected']:
                    print(f"   • {content['category'].upper()}: {content['confidence']*100:.0f}% confiança")
        else:
            print(f"\n🟢 Nenhum conteúdo impróprio detectado")

        # Resumo
        print(f"\n📝 Resumo: {result.get('summary')}")


def test_with_created_image():
    """Cria e testa com uma imagem simples criada"""
    print_section("4️⃣ TESTE COM IMAGEM CRIADA")

    try:
        from PIL import Image, ImageDraw, ImageFont

        # Criar imagem com texto
        img = Image.new('RGB', (400, 200), color='white')
        draw = ImageDraw.Draw(img)

        # Tentar usar fonte padrão
        try:
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            font = ImageFont.load_default()

        # Adicionar texto à imagem
        text = "CPF: 123.456.789-00\nEmail: teste@email.com\nTelefone: (11) 98765-4321"
        draw.text((20, 50), text, fill='black', font=font)

        # Salvar imagem
        test_image_path = "test_image.png"
        img.save(test_image_path)
        print(f"✅ Imagem criada: {test_image_path}")

        # Testar com essa imagem
        test_with_image(test_image_path)

    except Exception as e:
        print(f"❌ Erro ao criar imagem: {str(e)}")


def test_invalid_file():
    """Testa com arquivo inválido"""
    print_section("5️⃣ TESTE COM ARQUIVO INVÁLIDO")

    try:
        # Criar arquivo de texto
        with open("test.txt", 'w') as f:
            f.write("Isso é um arquivo de texto")

        # Tentar enviar
        with open("test.txt", 'rb') as f:
            files = {'file': ('test.txt', f, 'text/plain')}
            response = requests.post(f"{API_URL}/analyze", files=files)

        print(f"Status Code: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}")

        if response.status_code == 400:
            print("✅ API corretamente rejeitou arquivo inválido")

    except Exception as e:
        print(f"❌ Erro: {str(e)}")


def test_no_file():
    """Testa sem enviar arquivo"""
    print_section("6️⃣ TESTE SEM ARQUIVO")

    try:
        response = requests.post(f"{API_URL}/analyze")
        print(f"Status Code: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}")

        if response.status_code in [400, 422]:
            print("✅ API corretamente retornou erro quando arquivo faltou")

    except Exception as e:
        print(f"❌ Erro: {str(e)}")


def main():
    """Executa todos os testes"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║  🧪 TESTE COMPLETO DA API DE DETECÇÃO DE DADOS SENSÍVEIS   ║")
    print("╚════════════════════════════════════════════════════════════╝")

    # Testes básicos
    test_health()
    test_root()

    # Teste com imagem criada
    test_with_created_image()

    # Testes de erro
    test_invalid_file()
    test_no_file()

    # Se houver imagem de teste, usar
    if Path("sample.jpg").exists():
        test_with_image("sample.jpg")
    elif Path("sample.png").exists():
        test_with_image("sample.png")

    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║  ✅ TESTES CONCLUÍDOS                                      ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\n📚 Para mais testes, acesse: http://localhost:8000/docs\n")


if __name__ == "__main__":
    main()
