"""
Script para criar imagens de teste com dados sensíveis
Execute: python create_test_images.py
"""

from PIL import Image, ImageDraw, ImageFont
import os


def create_image_with_text(filename, texts, bg_color='white', text_color='black'):
    """Cria uma imagem com texto"""
    img = Image.new('RGB', (600, 400), color=bg_color)
    draw = ImageDraw.Draw(img)

    # Tentar usar fonte maior
    try:
        font = ImageFont.truetype("arial.ttf", 20)
        small_font = ImageFont.truetype("arial.ttf", 16)
    except:
        try:
            font = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", 20)
            small_font = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", 16)
        except:
            font = ImageFont.load_default()
            small_font = font

    y_position = 30
    for text in texts:
        draw.text((20, y_position), text, fill=text_color, font=font)
        y_position += 40

    img.save(filename)
    print(f"✅ Criada: {filename}")
    return filename


def create_test_suite():
    """Cria um conjunto de imagens de teste"""

    print("\n" + "="*60)
    print("  🖼️  CRIANDO IMAGENS DE TESTE")
    print("="*60 + "\n")

    # 1. Imagem com CPF
    create_image_with_text(
        "test_cpf.png",
        [
            "DOCUMENTO DO CLIENTE",
            "",
            "Nome: João Silva",
            "CPF: 123.456.789-00",
            "Data: 15/01/2024"
        ]
    )

    # 2. Imagem com múltiplos dados
    create_image_with_text(
        "test_multiple_data.png",
        [
            "FORMULÁRIO DE CADASTRO",
            "",
            "CPF: 987.654.321-00",
            "Email: joao@empresa.com",
            "Telefone: (11) 98765-4321",
            "Cartão: 1234 5678 9012 3456"
        ]
    )

    # 3. Imagem com CNPJ
    create_image_with_text(
        "test_cnpj.png",
        [
            "NOTA FISCAL",
            "",
            "CNPJ: 12.345.678/0001-00",
            "Razão Social: EMPRESA LTDA",
            "Data: 2024-01-15"
        ]
    )

    # 4. Imagem com RG
    create_image_with_text(
        "test_rg.png",
        [
            "CARTEIRA DE IDENTIDADE",
            "",
            "Nome: Maria Santos",
            "RG: 12.345.678-90",
            "Filiação: Ana Silva Santos"
        ]
    )

    # 5. Imagem limpa (sem dados sensíveis)
    create_image_with_text(
        "test_clean.png",
        [
            "DOCUMENTO PÚBLICO",
            "",
            "Este é um documento",
            "que não contém dados sensíveis",
            "Apenas texto comum"
        ]
    )

    # 6. Imagem com muito vermelho (teste de violência)
    img = Image.new('RGB', (600, 400), color=(200, 0, 0))  # Vermelho
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        try:
            font = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", 20)
        except:
            font = ImageFont.load_default()

    draw.text((20, 180), "IMAGEM COM MUITO VERMELHO", fill=(255, 255, 255), font=font)
    img.save("test_red_image.png")
    print(f"✅ Criada: test_red_image.png")

    # 7. Imagem com muitas cores de pele (teste de conteúdo adulto)
    img = Image.new('RGB', (600, 400), color=(200, 140, 100))  # Tom de pele
    draw = ImageDraw.Draw(img)
    draw.text((20, 180), "IMAGEM COM TONS DE PELE", fill=(50, 30, 20), font=font)
    img.save("test_skin_tones.png")
    print(f"✅ Criada: test_skin_tones.png")

    print("\n" + "="*60)
    print("  ✅ IMAGENS CRIADAS COM SUCESSO!")
    print("="*60)

    print("\n📊 Imagens disponíveis para teste:")
    print("""
    1. test_cpf.png
       └─ Contém: CPF (123.456.789-00)

    2. test_multiple_data.png
       └─ Contém: CPF, Email, Telefone, Cartão de Crédito

    3. test_cnpj.png
       └─ Contém: CNPJ (12.345.678/0001-00)

    4. test_rg.png
       └─ Contém: RG (12.345.678-90)

    5. test_clean.png
       └─ Contém: Nenhum dado sensível (controle)

    6. test_red_image.png
       └─ Teste de detecção de violência/sangue (cores vermelhas)

    7. test_skin_tones.png
       └─ Teste de detecção de conteúdo adulto (tons de pele)
    """)

    print("\n🧪 Para testar, execute:")
    print("    python test_api.py")
    print("\n    Ou com uma imagem específica:")
    print("    curl -X POST http://localhost:8000/analyze \\")
    print("         -F 'file=@test_cpf.png'")


if __name__ == "__main__":
    create_test_suite()
