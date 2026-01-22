#!/usr/bin/env python3
"""
Exemplos de Uso - Analisador GRATUITO com Ollama
100% offline, sem custos!
"""

from analisador_gratuito import AnalisadorPDFGratuito
from pathlib import Path


def exemplo_1_basico():
    """Exemplo 1: Uso básico mais simples"""
    print("=" * 80)
    print("EXEMPLO 1: Análise Básica GRATUITA")
    print("=" * 80)
    
    # Criar analisador
    analisador = AnalisadorPDFGratuito("livro.pdf")
    
    # Análise completa
    analisador.analisar_para_braille(
        usar_ocr=True,
        usar_ia=True,
        detalhamento='alto',
        modelo='llama3.2-vision'
    )
    
    # Gerar relatório
    analisador.gerar_relatorio_braille()
    
    print("\n✅ Pronto! 100% Gratuito!")


def exemplo_2_rapido():
    """Exemplo 2: Processamento rápido"""
    print("\n" + "=" * 80)
    print("EXEMPLO 2: Processamento RÁPIDO")
    print("=" * 80)
    
    analisador = AnalisadorPDFGratuito("documento.pdf")
    
    # Usar modelo mais rápido
    analisador.analisar_para_braille(
        usar_ocr=True,
        usar_ia=True,
        detalhamento='medio',  # Menos detalhado = mais rápido
        modelo='bakllava',     # Modelo mais rápido
        dpi=200                # Resolução menor = mais rápido
    )
    
    analisador.gerar_relatorio_braille()
    
    print("\n✅ Processamento rápido concluído!")


def exemplo_3_maxima_qualidade():
    """Exemplo 3: Máxima qualidade (mais lento)"""
    print("\n" + "=" * 80)
    print("EXEMPLO 3: MÁXIMA QUALIDADE")
    print("=" * 80)
    
    analisador = AnalisadorPDFGratuito("livro_importante.pdf")
    
    # Configurações para melhor qualidade
    analisador.analisar_para_braille(
        usar_ocr=True,
        usar_ia=True,
        detalhamento='alto',      # Máximo detalhamento
        modelo='llama3.2-vision', # Melhor modelo
        dpi=400                   # Alta resolução
    )
    
    analisador.gerar_relatorio_braille()
    
    print("\n✅ Máxima qualidade! Pode demorar mais.")


def exemplo_4_sem_ia():
    """Exemplo 4: Apenas OCR (sem IA)"""
    print("\n" + "=" * 80)
    print("EXEMPLO 4: Apenas OCR (Sem IA)")
    print("=" * 80)
    
    analisador = AnalisadorPDFGratuito("documento_simples.pdf")
    
    # Sem IA, apenas extração de texto
    analisador.analisar_para_braille(
        usar_ocr=True,
        usar_ia=False  # Desabilitar IA
    )
    
    analisador.gerar_relatorio_braille()
    
    print("\n✅ Processamento sem IA concluído!")


def exemplo_5_lote():
    """Exemplo 5: Processar vários PDFs"""
    print("\n" + "=" * 80)
    print("EXEMPLO 5: Processar em LOTE")
    print("=" * 80)
    
    # Processar todos PDFs de uma pasta
    pasta = Path("./livros")
    pdfs = list(pasta.glob("*.pdf"))
    
    print(f"\nEncontrados {len(pdfs)} arquivos PDF\n")
    
    for i, pdf in enumerate(pdfs, 1):
        print(f"📚 [{i}/{len(pdfs)}] Processando: {pdf.name}")
        
        try:
            analisador = AnalisadorPDFGratuito(pdf)
            
            # Análise com configuração balanceada
            analisador.analisar_para_braille(
                usar_ocr=True,
                usar_ia=True,
                detalhamento='medio',  # Balanceado
                modelo='llava',        # Rápido
                dpi=300
            )
            
            # Salvar com nome organizado
            nome_saida = f"braille/{pdf.stem}_braille.txt"
            analisador.gerar_relatorio_braille(nome_saida)
            
            print(f"  ✅ Salvo: {nome_saida}\n")
            
        except Exception as e:
            print(f"  ❌ Erro: {e}\n")
    
    print(f"✅ Lote processado! {len(pdfs)} arquivos")


def exemplo_6_comparar_modelos():
    """Exemplo 6: Comparar diferentes modelos"""
    print("\n" + "=" * 80)
    print("EXEMPLO 6: Comparar MODELOS")
    print("=" * 80)
    
    arquivo = "teste.pdf"
    modelos = ['llama3.2-vision', 'llava', 'bakllava']
    
    for modelo in modelos:
        print(f"\n🤖 Testando modelo: {modelo}")
        
        try:
            analisador = AnalisadorPDFGratuito(arquivo)
            
            import time
            inicio = time.time()
            
            analisador.analisar_para_braille(
                usar_ocr=False,  # Desabilitar para focar na IA
                usar_ia=True,
                detalhamento='medio',
                modelo=modelo
            )
            
            tempo = time.time() - inicio
            
            analisador.gerar_relatorio_braille(f"teste_{modelo}.txt")
            
            print(f"  ✅ Tempo: {tempo:.1f}s")
            
        except Exception as e:
            print(f"  ❌ Erro: {e}")
    
    print("\n✅ Comparação concluída! Veja os arquivos gerados.")


def exemplo_7_personalizado():
    """Exemplo 7: Controle total passo a passo"""
    print("\n" + "=" * 80)
    print("EXEMPLO 7: Controle PERSONALIZADO")
    print("=" * 80)
    
    analisador = AnalisadorPDFGratuito("manual.pdf")
    
    # Executar cada etapa individualmente
    print("\n1️⃣ Extraindo metadados...")
    analisador.extrair_metadados()
    
    print("\n2️⃣ Extraindo texto...")
    analisador.extrair_texto()
    
    print("\n3️⃣ Aplicando OCR...")
    analisador.aplicar_ocr(dpi=300, lang='por')
    
    print("\n4️⃣ Descrevendo imagens com IA...")
    analisador.descrever_imagens_ollama(
        dpi=300,
        detalhamento='alto',
        modelo='llama3.2-vision'
    )
    
    # Gerar múltiplos formatos
    print("\n5️⃣ Gerando outputs...")
    analisador.gerar_relatorio_braille("manual_braille.txt")
    analisador.salvar_json("manual_dados.json")
    
    # Estatísticas
    print("\n📊 Estatísticas:")
    print(f"  Páginas: {analisador.resultado['total_paginas']}")
    print(f"  Texto: {len(analisador.resultado['texto_extraido'])} páginas")
    print(f"  OCR: {len(analisador.resultado['texto_ocr'])} páginas")
    print(f"  Imagens: {len(analisador.resultado['imagens_descritas'])}")
    
    print("\n✅ Processamento personalizado concluído!")


def exemplo_8_verificar_ollama():
    """Exemplo 8: Verificar instalação do Ollama"""
    print("\n" + "=" * 80)
    print("EXEMPLO 8: Verificar INSTALAÇÃO")
    print("=" * 80)
    
    import subprocess
    
    # Verificar Ollama
    print("\n🔍 Verificando Ollama...")
    try:
        result = subprocess.run(['ollama', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(f"  ✅ Ollama instalado: {result.stdout.strip()}")
        else:
            print("  ❌ Ollama não encontrado")
            print("\n📖 Para instalar:")
            print("   curl -fsSL https://ollama.com/install.sh | sh")
    except FileNotFoundError:
        print("  ❌ Ollama não instalado")
        print("\n📖 Para instalar:")
        print("   curl -fsSL https://ollama.com/install.sh | sh")
    
    # Listar modelos
    print("\n🔍 Verificando modelos instalados...")
    try:
        result = subprocess.run(['ollama', 'list'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("  Modelos disponíveis:")
            print(result.stdout)
        else:
            print("  ⚠️  Nenhum modelo instalado")
            print("\n📖 Para instalar modelo:")
            print("   ollama pull llama3.2-vision")
    except:
        print("  ❌ Não foi possível listar modelos")
    
    # Verificar se está rodando
    print("\n🔍 Verificando se Ollama está rodando...")
    try:
        result = subprocess.run(['pgrep', '-f', 'ollama'], 
                              capture_output=True, text=True)
        if result.stdout.strip():
            print("  ✅ Ollama está rodando")
        else:
            print("  ⚠️  Ollama não está rodando")
            print("\n📖 Para iniciar:")
            print("   ollama serve")
    except:
        print("  ⚠️  Não foi possível verificar")
    
    print("\n✅ Verificação concluída!")


def exemplo_9_primeira_vez():
    """Exemplo 9: Guia para primeira vez"""
    print("\n" + "=" * 80)
    print("EXEMPLO 9: PRIMEIRA VEZ - Passo a Passo")
    print("=" * 80)
    
    print("\n📚 Se é sua primeira vez, siga estes passos:\n")
    
    print("1️⃣ Instalar Ollama:")
    print("   curl -fsSL https://ollama.com/install.sh | sh")
    
    print("\n2️⃣ Iniciar Ollama (em outro terminal):")
    print("   ollama serve")
    
    print("\n3️⃣ Baixar modelo de visão:")
    print("   ollama pull llama3.2-vision")
    print("   (Aguarde o download ~7GB)")
    
    print("\n4️⃣ Testar com PDF pequeno:")
    print("   python analisador_gratuito.py teste.pdf")
    
    print("\n5️⃣ Ver resultado:")
    print("   cat teste_braille.txt")
    
    print("\n✅ Pronto! Agora você pode processar seus PDFs!")
    
    # Verificar se tudo está OK
    print("\n" + "=" * 80)
    exemplo_8_verificar_ollama()


if __name__ == "__main__":
    print("🚀 EXEMPLOS - ANALISADOR GRATUITO COM OLLAMA")
    print("=" * 80)
    print("\n100% OFFLINE | 100% GRATUITO | SEM CUSTOS DE API")
    print("\nEscolha um exemplo:")
    print("1. Análise Básica")
    print("2. Processamento Rápido")
    print("3. Máxima Qualidade")
    print("4. Apenas OCR (sem IA)")
    print("5. Processar em Lote")
    print("6. Comparar Modelos")
    print("7. Controle Personalizado")
    print("8. Verificar Instalação")
    print("9. Primeira Vez - Guia Completo")
    print("\nDescomente a função desejada para executar:")
    print("=" * 80)
    
    # Descomente para executar:
    # exemplo_1_basico()
    # exemplo_2_rapido()
    # exemplo_3_maxima_qualidade()
    # exemplo_4_sem_ia()
    # exemplo_5_lote()
    # exemplo_6_comparar_modelos()
    # exemplo_7_personalizado()
    # exemplo_8_verificar_ollama()
    # exemplo_9_primeira_vez()
    
    print("\n💡 Primeira vez? Execute:")
    print("   Descomente: exemplo_9_primeira_vez()")
    print("\n💡 Já tem Ollama instalado? Execute:")
    print("   Descomente: exemplo_1_basico()")
