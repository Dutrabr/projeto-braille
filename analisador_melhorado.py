#!/usr/bin/env python3
"""
Analisador de PDF para Braille - VERSÃO MELHORADA
Corrige problemas de OCR e caracteres estranhos
100% Gratuito com Ollama
"""

import os
import sys
import re
from pathlib import Path
from datetime import datetime
import pdfplumber
from pdf2image import convert_from_path
import pytesseract
from pypdf import PdfReader
from PIL import Image
import io
import json
import subprocess


class AnalisadorPDFMelhorado:
    def __init__(self, arquivo_pdf):
        """Inicializa o analisador melhorado"""
        self.arquivo_pdf = Path(arquivo_pdf)
        if not self.arquivo_pdf.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_pdf}")
        
        self.nome_base = self.arquivo_pdf.stem
        self.ollama_disponivel = self._verificar_ollama()
        
        self.resultado = {
            'arquivo': self.arquivo_pdf.name,
            'data_analise': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'total_paginas': 0,
            'texto_extraido': [],
            'imagens_descritas': [],
            'texto_ocr': [],
            'texto_corrigido_ia': [],
            'metadados': {}
        }
    
    def _verificar_ollama(self):
        """Verifica se Ollama está instalado"""
        try:
            result = subprocess.run(['ollama', 'list'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=5)
            return result.returncode == 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
    
    def _limpar_texto_ocr(self, texto):
        """
        Limpa caracteres estranhos do OCR
        """
        if not texto:
            return ""
        
        # Dicionário de substituições comuns
        substituicoes = {
            'Ǚ': '"',
            '¢': 'a',
            '©': 'ç',
            '£': 'ã',
            '¥': 'ão',
            '¯': 'í',
            '«': 'é',
            '¬': 'ê',
            'µ': 'ó',
            '¶': 'ô',
            '·': 'õ',
            '¤': 'â',
            'C': ' ',  # C sozinho geralmente é espaço mal interpretado
            '': '',  # Remove caracteres invisíveis
            '': '',
            '': '',
        }
        
        texto_limpo = texto
        for antigo, novo in substituicoes.items():
            texto_limpo = texto_limpo.replace(antigo, novo)
        
        # Remove múltiplos espaços
        texto_limpo = re.sub(r'\s+', ' ', texto_limpo)
        
        # Remove espaços antes de pontuação
        texto_limpo = re.sub(r'\s+([.,;:!?])', r'\1', texto_limpo)
        
        return texto_limpo.strip()
    
    def extrair_metadados(self):
        """Extrai metadados do PDF"""
        try:
            reader = PdfReader(self.arquivo_pdf)
            meta = reader.metadata
            
            if meta:
                self.resultado['metadados'] = {
                    'titulo': meta.title if meta.title else 'Não especificado',
                    'autor': meta.author if meta.author else 'Não especificado',
                    'assunto': meta.subject if meta.subject else 'Não especificado',
                    'criador': meta.creator if meta.creator else 'Não especificado',
                }
            
            self.resultado['total_paginas'] = len(reader.pages)
            print(f"✓ Metadados extraídos - Total de páginas: {self.resultado['total_paginas']}")
        except Exception as e:
            print(f"⚠ Erro ao extrair metadados: {e}")
    
    def extrair_texto(self):
        """Extrai texto do PDF com limpeza"""
        print("\n📄 Extraindo texto do PDF...")
        try:
            with pdfplumber.open(self.arquivo_pdf) as pdf:
                for i, page in enumerate(pdf.pages, 1):
                    texto = page.extract_text()
                    if texto and texto.strip():
                        # Limpar texto extraído
                        texto_limpo = self._limpar_texto_ocr(texto)
                        
                        self.resultado['texto_extraido'].append({
                            'pagina': i,
                            'texto': texto_limpo,
                            'tipo': 'texto_nativo'
                        })
                        print(f"  ✓ Página {i}: {len(texto_limpo)} caracteres")
                    else:
                        print(f"  ⚠ Página {i}: Sem texto nativo")
        except Exception as e:
            print(f"❌ Erro ao extrair texto: {e}")
    
    def aplicar_ocr_melhorado(self, dpi=300, lang='por'):
        """
        Aplica OCR com melhorias e limpeza de texto
        """
        print(f"\n🔍 Aplicando OCR melhorado (idioma: {lang})...")
        try:
            images = convert_from_path(self.arquivo_pdf, dpi=dpi, fmt='jpeg')
            print(f"  ✓ {len(images)} página(s) convertida(s)")
            
            for i, image in enumerate(images, 1):
                print(f"  🔍 OCR na página {i}...")
                try:
                    # Configuração melhorada do Tesseract
                    config = '--psm 6 --oem 3'  # Melhor para blocos de texto
                    texto_ocr = pytesseract.image_to_string(image, lang=lang, config=config)
                    
                    if texto_ocr.strip():
                        # Limpar texto OCR
                        texto_limpo = self._limpar_texto_ocr(texto_ocr)
                        
                        self.resultado['texto_ocr'].append({
                            'pagina': i,
                            'texto': texto_limpo,
                            'num_caracteres': len(texto_limpo)
                        })
                        print(f"    ✓ {len(texto_limpo)} caracteres extraídos")
                    else:
                        print(f"    ⚠ Nenhum texto detectado")
                except Exception as e:
                    print(f"    ❌ Erro no OCR: {e}")
        
        except Exception as e:
            print(f"❌ Erro ao processar OCR: {e}")
    
    def corrigir_texto_com_ia(self, modelo='llama3.2-vision'):
        """
        Usa IA para corrigir e melhorar texto extraído com problemas
        """
        print(f"\n🔧 Corrigindo texto com IA ({modelo})...")
        
        if not self.ollama_disponivel:
            print("❌ Ollama não disponível")
            return
        
        # Processar textos com problemas (muitos caracteres estranhos)
        for item in self.resultado['texto_extraido']:
            texto = item['texto']
            
            # Detectar se tem muitos caracteres problemáticos
            chars_estranhos = sum(1 for c in texto if ord(c) > 127)
            proporcao = chars_estranhos / len(texto) if len(texto) > 0 else 0
            
            if proporcao > 0.05:  # Se mais de 5% são caracteres estranhos
                print(f"  🔧 Corrigindo página {item['pagina']}...")
                
                prompt = f"""Este texto foi extraído de um PDF com OCR e contém erros de codificação.
                
Por favor, corrija o texto mantendo o significado original:

{texto[:500]}...

Forneça apenas o texto corrigido, sem explicações."""
                
                try:
                    # Chamar Ollama via subprocess
                    result = subprocess.run(
                        ['ollama', 'run', modelo, prompt],
                        capture_output=True,
                        text=True,
                        timeout=60
                    )
                    
                    if result.returncode == 0 and result.stdout.strip():
                        texto_corrigido = result.stdout.strip()
                        
                        self.resultado['texto_corrigido_ia'].append({
                            'pagina': item['pagina'],
                            'texto_original': texto[:200],
                            'texto_corrigido': texto_corrigido
                        })
                        
                        print(f"    ✅ Texto corrigido")
                except Exception as e:
                    print(f"    ❌ Erro: {e}")
    
    def descrever_imagens_ollama(self, dpi=300, detalhamento='alto', modelo='llama3.2-vision'):
        """
        Usa Ollama para descrever imagens EM PORTUGUÊS
        """
        print(f"\n🤖 Gerando descrições com IA ({modelo})...")
        
        if not self.ollama_disponivel:
            print("❌ Ollama não disponível")
            return
        
        prompts = {
            'basico': """Descreva esta imagem de um livro didático do 6º ano EM PORTUGUÊS CLARO.
            Seja direto e objetivo para um estudante com deficiência visual.""",
            
            'medio': """Descreva esta imagem de um livro didático do 6º ano EM PORTUGUÊS.
            
            Inclua:
            - O que a imagem mostra
            - Elementos principais
            - Texto visível
            - Propósito educacional
            
            Responda em PORTUGUÊS, de forma clara para estudantes.""",
            
            'alto': """Você está descrevendo esta imagem de um livro didático do 6º ano para um ESTUDANTE COM DEFICIÊNCIA VISUAL que vai ler em Braille.

IMPORTANTE: Responda COMPLETAMENTE EM PORTUGUÊS BRASILEIRO.

Descreva de forma MUITO DETALHADA:

1. VISÃO GERAL: O que é a imagem (ilustração, gráfico, foto, diagrama)?

2. CONTEÚDO PRINCIPAL: Descreva todos os elementos visuais

3. TEXTO NA IMAGEM: Transcreva TODO texto visível

4. CORES E FORMAS: Descreva cores, formas, tamanhos relativos

5. ORGANIZAÇÃO ESPACIAL: Descreva posições (topo, centro, base, esquerda, direita)

6. PROPÓSITO EDUCACIONAL: Explique o que a imagem ensina

Se for:
- GRÁFICO: descreva eixos, dados, tendências, valores
- DIAGRAMA: explique conexões, setas, fluxo
- ILUSTRAÇÃO: descreva cena, personagens, objetos
- FOTO: descreva pessoas, ambiente, ação

Seja específico, completo e didático. O estudante precisa entender TUDO que está na imagem.

RESPONDA TUDO EM PORTUGUÊS BRASILEIRO."""
        }
        
        prompt_base = prompts.get(detalhamento, prompts['medio'])
        
        try:
            images = convert_from_path(self.arquivo_pdf, dpi=dpi, fmt='jpeg')
            print(f"  ✓ {len(images)} página(s) convertida(s)")
            
            for i, image in enumerate(images, 1):
                print(f"  🎨 Analisando página {i}...")
                
                try:
                    # Salvar imagem temporária
                    temp_img = f"/tmp/temp_page_{i}.jpg"
                    image.save(temp_img, 'JPEG', quality=85)
                    
                    # Preparar comando com prompt em português
                    prompt_completo = f"{prompt_base}\n\nIMPORTANTE: Responda em PORTUGUÊS BRASILEIRO."
                    
                    # Chamar Ollama com imagem
                    process = subprocess.Popen(
                        ['ollama', 'run', modelo],
                        stdin=subprocess.PIPE,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True
                    )
                    
                    # Enviar prompt
                    stdout, stderr = process.communicate(
                        input=f"{prompt_completo}\n\n[Imagem: {temp_img}]",
                        timeout=120
                    )
                    
                    if stdout and stdout.strip():
                        descricao = stdout.strip()
                        
                        self.resultado['imagens_descritas'].append({
                            'pagina': i,
                            'descricao': descricao,
                            'detalhamento': detalhamento,
                            'modelo': modelo,
                            'num_caracteres': len(descricao)
                        })
                        
                        print(f"    ✅ Descrição gerada ({len(descricao)} caracteres)")
                    
                    # Limpar
                    if os.path.exists(temp_img):
                        os.remove(temp_img)
                
                except subprocess.TimeoutExpired:
                    print(f"    ⏱️  Timeout na página {i}")
                except Exception as e:
                    print(f"    ❌ Erro: {e}")
        
        except Exception as e:
            print(f"❌ Erro geral: {e}")
    
    def gerar_relatorio_braille(self, arquivo_saida=None):
        """Gera relatório formatado para Braille"""
        if not arquivo_saida:
            arquivo_saida = f"{self.nome_base}_braille.txt"
        
        print(f"\n📝 Gerando relatório: {arquivo_saida}")
        
        with open(arquivo_saida, 'w', encoding='utf-8') as f:
            # Cabeçalho
            f.write("=" * 80 + "\n")
            f.write("DOCUMENTO ADAPTADO PARA BRAILLE\n")
            f.write("Sistema: IA Local Gratuita (Ollama) - VERSÃO MELHORADA\n")
            f.write("=" * 80 + "\n\n")
            
            f.write(f"Arquivo original: {self.resultado['arquivo']}\n")
            f.write(f"Data de conversão: {self.resultado['data_analise']}\n")
            f.write(f"Total de páginas: {self.resultado['total_paginas']}\n")
            f.write("\n" + "=" * 80 + "\n\n")
            
            # Processar por página
            for num_pagina in range(1, self.resultado['total_paginas'] + 1):
                f.write(f"\n{'=' * 80}\n")
                f.write(f"PÁGINA {num_pagina}\n")
                f.write(f"{'=' * 80}\n\n")
                
                # Texto extraído (limpo)
                texto_nativo = [t for t in self.resultado['texto_extraido'] if t['pagina'] == num_pagina]
                if texto_nativo:
                    f.write("[TEXTO DO LIVRO]\n\n")
                    f.write(texto_nativo[0]['texto'])
                    f.write("\n\n")
                
                # Descrição da imagem
                imagem_descrita = [img for img in self.resultado['imagens_descritas'] if img['pagina'] == num_pagina]
                if imagem_descrita:
                    f.write("-" * 80 + "\n")
                    f.write("[DESCRIÇÃO DA IMAGEM]\n\n")
                    f.write(imagem_descrita[0]['descricao'])
                    f.write("\n\n")
                    f.write("-" * 80 + "\n\n")
                
                # OCR (se não tem texto nativo)
                if not texto_nativo:
                    texto_ocr = [t for t in self.resultado['texto_ocr'] if t['pagina'] == num_pagina]
                    if texto_ocr:
                        f.write("[TEXTO EXTRAÍDO POR OCR]\n\n")
                        f.write(texto_ocr[0]['texto'])
                        f.write("\n\n")
            
            # Rodapé
            f.write("\n" + "=" * 80 + "\n")
            f.write("FIM DO DOCUMENTO\n")
            f.write("=" * 80 + "\n")
            f.write("\nProcessado com IA local gratuita (Ollama)\n")
            f.write("Texto limpo e corrigido automaticamente\n")
        
        print(f"✅ Relatório salvo: {arquivo_saida}")
        return arquivo_saida
    
    def analisar_para_braille(self, usar_ocr=True, usar_ia=True, 
                             detalhamento='alto', dpi=300, idioma_ocr='por', 
                             modelo='llama3.2-vision'):
        """Análise completa melhorada"""
        print(f"\n🚀 ANÁLISE MELHORADA PARA BRAILLE")
        print(f"   Arquivo: {self.arquivo_pdf.name}")
        print(f"   Limpeza automática: SIM")
        print(f"   IA: {'Sim' if usar_ia else 'Não'}")
        print("=" * 80)
        
        self.extrair_metadados()
        self.extrair_texto()  # Já faz limpeza automática
        
        if usar_ocr:
            self.aplicar_ocr_melhorado(dpi=dpi, lang=idioma_ocr)
        
        if usar_ia:
            self.descrever_imagens_ollama(dpi=dpi, detalhamento=detalhamento, modelo=modelo)
        
        print("\n" + "=" * 80)
        print("✅ Análise concluída!")
        
        return self.resultado
    
    def salvar_json(self, arquivo_saida=None):
        """Salva dados em JSON"""
        if not arquivo_saida:
            arquivo_saida = f"{self.nome_base}_dados.json"
        
        with open(arquivo_saida, 'w', encoding='utf-8') as f:
            json.dump(self.resultado, f, ensure_ascii=False, indent=2)
        
        print(f"✓ Dados salvos: {arquivo_saida}")
        return arquivo_saida


def main():
    """Função principal"""
    if len(sys.argv) < 2:
        print("=" * 80)
        print("ANALISADOR DE PDF MELHORADO - 100% GRATUITO")
        print("Corrige problemas de OCR automaticamente!")
        print("=" * 80)
        print("\nUso: python analisador_melhorado.py <arquivo.pdf> [opções]")
        print("\nOpções:")
        print("  --sem-ocr          Desabilita OCR")
        print("  --sem-ia           Desabilita descrição de imagens")
        print("  --detalhamento=X   basico, medio, alto (padrão: alto)")
        print("  --modelo=X         llama3.2-vision, llava, bakllava")
        print("  --dpi=X            Resolução (padrão: 300)")
        print("\nExemplo:")
        print('  python analisador_melhorado.py "Miolo 6 ano PART1.pdf"')
        sys.exit(1)
    
    arquivo_pdf = sys.argv[1]
    
    # Argumentos
    usar_ocr = '--sem-ocr' not in sys.argv
    usar_ia = '--sem-ia' not in sys.argv
    detalhamento = 'alto'
    dpi = 300
    modelo = 'llama3.2-vision'
    
    for arg in sys.argv[2:]:
        if arg.startswith('--detalhamento='):
            detalhamento = arg.split('=')[1]
        elif arg.startswith('--dpi='):
            dpi = int(arg.split('=')[1])
        elif arg.startswith('--modelo='):
            modelo = arg.split('=')[1]
    
    try:
        analisador = AnalisadorPDFMelhorado(arquivo_pdf)
        
        analisador.analisar_para_braille(
            usar_ocr=usar_ocr,
            usar_ia=usar_ia,
            detalhamento=detalhamento,
            dpi=dpi,
            modelo=modelo
        )
        
        arquivo_braille = analisador.gerar_relatorio_braille()
        arquivo_json = analisador.salvar_json()
        
        print(f"\n📊 Resumo:")
        print(f"  • Páginas: {analisador.resultado['total_paginas']}")
        print(f"  • Texto extraído: {len(analisador.resultado['texto_extraido'])}")
        print(f"  • OCR: {len(analisador.resultado['texto_ocr'])}")
        print(f"  • Imagens descritas: {len(analisador.resultado['imagens_descritas'])}")
        print(f"\n📄 Arquivos:")
        print(f"  • {arquivo_braille}")
        print(f"  • {arquivo_json}")
        print(f"\n✅ Pronto para Braille! Texto limpo e corrigido!")
        
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
