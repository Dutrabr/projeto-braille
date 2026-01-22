#!/usr/bin/env python3
"""
Analisador de PDF para Braille - GOOGLE GEMINI API
100% Gratuito - 60 requisições/minuto grátis
Melhor qualidade de descrição!
"""

import os
import sys
import re
import base64
from pathlib import Path
from datetime import datetime
import pdfplumber
from pdf2image import convert_from_path
from pypdf import PdfReader
import requests
from io import BytesIO
import json


def carregar_token_env():
    """Carrega API key do arquivo .env"""
    env_file = Path('.env')
    if env_file.exists():
        with open(env_file, 'r') as f:
            for linha in f:
                if linha.startswith('GEMINI_API_KEY='):
                    key = linha.split('=', 1)[1].strip()
                    return key.strip('"').strip("'")
    return None


class AnalisadorGemini:
    def __init__(self, arquivo_pdf, api_key=None):
        """
        Inicializa com Google Gemini API
        
        Args:
            arquivo_pdf: Caminho do PDF
            api_key: Chave da API Gemini (gratuita)
        """
        self.arquivo_pdf = Path(arquivo_pdf)
        if not self.arquivo_pdf.exists():
            raise FileNotFoundError(f"❌ Arquivo não encontrado: {arquivo_pdf}")
        
        self.nome_base = self.arquivo_pdf.stem
        
        # API Key
        self.api_key = api_key or carregar_token_env() or os.environ.get('GEMINI_API_KEY')
        
        if self.api_key:
            print(f"✓ API Key Gemini configurada")
        else:
            print("\n⚠️  API Key não encontrada!")
            print("\n📖 Como obter GRATUITAMENTE:")
            print("   1. Acesse: https://makersuite.google.com/app/apikey")
            print("   2. Clique 'Create API Key'")
            print("   3. Copie a chave")
            print("\n📝 Depois configure:")
            print("   echo 'GEMINI_API_KEY=sua-chave' > .env")
            print("\n💡 Gemini é GRATUITO:")
            print("   • 60 requisições/minuto")
            print("   • Descrições MUITO melhores")
            print("   • Em português nativo")
        
        # URL da API (gemini-pro-vision aceita imagens)
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro-vision:generateContent?key={self.api_key}"
        
        self.resultado = {
            'arquivo': self.arquivo_pdf.name,
            'data_analise': datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
            'total_paginas': 0,
            'paginas': []
        }
    
    def _normalizar_texto(self, texto):
        """Normaliza texto"""
        if not texto:
            return ""
        
        mapa = {
            'Ǚ': '"', '¢': 'à', '©': 'ç', '£': 'ã', '¥': 'ão',
            '¯': 'í', '«': 'é', '¬': 'ê', 'µ': 'ó', '¶': 'ô',
            '·': 'õ', '¤': 'â', 'ȑ': 'fi', 'Ȓ': 'fl'
        }
        
        texto_limpo = texto
        for antigo, novo in mapa.items():
            texto_limpo = texto_limpo.replace(antigo, novo)
        
        texto_limpo = re.sub(r'([A-ZÀ-Ú])\1+', r'\1', texto_limpo)
        texto_limpo = re.sub(r'\s+', ' ', texto_limpo)
        
        return texto_limpo.strip()
    
    def _descrever_imagem_gemini(self, imagem_pil, num_pagina):
        """
        Descreve imagem usando Google Gemini
        """
        if not self.api_key:
            return None
        
        try:
            # Converter imagem para base64
            buffered = BytesIO()
            imagem_pil.save(buffered, format="JPEG", quality=85)
            img_base64 = base64.b64encode(buffered.getvalue()).decode()
            
            # Prompt em português
            prompt = f"""Esta é a página {num_pagina} de um livro didático brasileiro do 6º ano de História.

Você está descrevendo esta imagem para um ESTUDANTE COM DEFICIÊNCIA VISUAL que vai ler em Braille.

IMPORTANTE: Responda SOMENTE em PORTUGUÊS BRASILEIRO claro e simples.

Faça uma descrição MUITO DETALHADA e DIDÁTICA:

1. TIPO DE CONTEÚDO:
   - É ilustração, foto, gráfico, diagrama, mapa, linha do tempo, ou outro?

2. TEXTO VISÍVEL:
   - Transcreva TODO o texto que aparece (títulos, legendas, rótulos, números)

3. DESCRIÇÃO VISUAL COMPLETA:
   - Cores predominantes
   - Formas, objetos, símbolos
   - Pessoas (se houver): aparência, ações, posições
   - Organização espacial (topo, centro, base, esquerda, direita)

4. SE FOR GRÁFICO/DIAGRAMA/MAPA:
   - Tipo específico (barras, pizza, linha, fluxograma, etc)
   - Eixos, escalas, unidades
   - Dados importantes e valores
   - Tendências, padrões, comparações
   - Legenda completa

5. SE FOR LINHA DO TEMPO:
   - Período abrangido
   - Eventos principais e suas datas
   - Conexões entre eventos

6. CONTEXTO EDUCACIONAL:
   - O que esta imagem ensina?
   - Qual conceito histórico está sendo ilustrado?
   - Como se relaciona com o conteúdo de História?

Seja EXTREMAMENTE detalhado e use linguagem clara. O estudante precisa "ver" a imagem através da sua descrição.

RESPONDA EM PORTUGUÊS BRASILEIRO."""

            # Preparar requisição
            payload = {
                "contents": [
                    {
                        "parts": [
                            {"text": prompt},
                            {
                                "inline_data": {
                                    "mime_type": "image/jpeg",
                                    "data": img_base64
                                }
                            }
                        ]
                    }
                ],
                "generationConfig": {
                    "temperature": 0.4,
                    "maxOutputTokens": 2048
                }
            }
            
            # Fazer requisição
            response = requests.post(
                self.api_url,
                headers={"Content-Type": "application/json"},
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                
                # Extrair texto da resposta
                if 'candidates' in result and len(result['candidates']) > 0:
                    candidate = result['candidates'][0]
                    if 'content' in candidate and 'parts' in candidate['content']:
                        parts = candidate['content']['parts']
                        descricao = ' '.join([p.get('text', '') for p in parts])
                        
                        if descricao and len(descricao) > 50:
                            return descricao
                
                return None
            
            elif response.status_code == 429:
                print(f"     ⏱️  Rate limit - aguarde um momento")
                return None
            else:
                error_msg = response.text[:200] if response.text else 'Erro desconhecido'
                print(f"     ❌ Erro API: {response.status_code} - {error_msg}")
                return None
                
        except requests.Timeout:
            print(f"     ⏱️  Timeout")
            return None
        except Exception as e:
            print(f"     ❌ Erro: {e}")
            return None
    
    def processar_pagina(self, num_pagina, usar_ia=True):
        """Processa uma página"""
        print(f"\n{'='*60}")
        print(f"📄 Página {num_pagina}")
        print(f"{'='*60}")
        
        pagina_info = {
            'numero': num_pagina,
            'texto': '',
            'descricao_imagem': ''
        }
        
        # Extrair texto
        print(f"  📝 Extraindo texto...")
        try:
            with pdfplumber.open(self.arquivo_pdf) as pdf:
                if num_pagina <= len(pdf.pages):
                    page = pdf.pages[num_pagina - 1]
                    texto = page.extract_text()
                    
                    if texto:
                        texto_limpo = self._normalizar_texto(texto)
                        pagina_info['texto'] = texto_limpo
                        print(f"     ✓ {len(texto_limpo)} caracteres")
        except Exception as e:
            print(f"     ❌ Erro: {e}")
        
        # Descrever imagem
        if usar_ia and self.api_key:
            print(f"  🎨 Analisando com Google Gemini...")
            try:
                images = convert_from_path(
                    self.arquivo_pdf,
                    first_page=num_pagina,
                    last_page=num_pagina,
                    dpi=300  # Boa qualidade para Gemini
                )
                
                if images:
                    descricao = self._descrever_imagem_gemini(images[0], num_pagina)
                    
                    if descricao:
                        # Formatar descrição
                        texto_desc = f"[DESCRIÇÃO DA IMAGEM]\n"
                        texto_desc += f"Gerada por Google Gemini AI\n\n"
                        texto_desc += descricao
                        
                        pagina_info['descricao_imagem'] = texto_desc
                        print(f"     ✓ Descrição gerada ({len(descricao)} caracteres)")
                    else:
                        print(f"     ⚠️  Sem descrição")
                        
            except Exception as e:
                print(f"     ❌ Erro: {e}")
        
        return pagina_info
    
    def gerar_relatorio_braille(self, arquivo_saida=None):
        """Gera relatório"""
        if not arquivo_saida:
            arquivo_saida = f"{self.nome_base}_BRAILLE_GEMINI.txt"
        
        print(f"\n{'='*80}")
        print(f"📝 Gerando Relatório")
        print(f"{'='*80}")
        
        with open(arquivo_saida, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("LIVRO ADAPTADO PARA BRAILLE\n")
            f.write("Descrições geradas por Google Gemini AI\n")
            f.write("=" * 80 + "\n\n")
            
            f.write(f"Arquivo: {self.resultado['arquivo']}\n")
            f.write(f"Data: {self.resultado['data_analise']}\n")
            f.write(f"Páginas processadas: {len(self.resultado['paginas'])}\n")
            f.write("\n" + "=" * 80 + "\n")
            
            for pagina in self.resultado['paginas']:
                num = pagina['numero']
                
                f.write(f"\n\n{'=' * 80}\n")
                f.write(f"PÁGINA {num}\n")
                f.write(f"{'=' * 80}\n\n")
                
                if pagina['texto']:
                    f.write("[TEXTO DO LIVRO]\n\n")
                    f.write(pagina['texto'])
                    f.write("\n\n")
                
                if pagina['descricao_imagem']:
                    f.write("-" * 80 + "\n")
                    f.write(pagina['descricao_imagem'])
                    f.write("\n")
                    f.write("-" * 80 + "\n")
            
            f.write("\n\n" + "=" * 80 + "\n")
            f.write("FIM DO DOCUMENTO\n")
            f.write("=" * 80 + "\n")
        
        print(f"✅ Salvo: {arquivo_saida}")
        return arquivo_saida
    
    def processar_completo(self, inicio=1, fim=None, usar_ia=True):
        """Processa PDF"""
        print("\n" + "=" * 80)
        print("🚀 ANALISADOR COM GOOGLE GEMINI")
        print("Gratuito - 60 requisições/minuto - Melhor qualidade")
        print("=" * 80)
        print(f"\n📚 {self.arquivo_pdf.name}")
        
        if not self.api_key:
            print("\n⚠️  Continuando SEM descrição de imagens")
            usar_ia = False
        
        # Metadados
        try:
            reader = PdfReader(self.arquivo_pdf)
            self.resultado['total_paginas'] = len(reader.pages)
            print(f"✓ {self.resultado['total_paginas']} páginas")
        except Exception as e:
            print(f"⚠️  Erro: {e}")
            return
        
        if fim is None:
            fim = self.resultado['total_paginas']
        fim = min(fim, self.resultado['total_paginas'])
        
        print(f"\n📄 Processando páginas {inicio} a {fim}")
        print(f"🤖 IA: {'SIM (Google Gemini)' if usar_ia else 'NÃO'}")
        
        # Processar
        for num in range(inicio, fim + 1):
            try:
                pagina_info = self.processar_pagina(num, usar_ia)
                self.resultado['paginas'].append(pagina_info)
            except KeyboardInterrupt:
                print("\n\n⚠️  Cancelado")
                break
            except Exception as e:
                print(f"\n❌ Erro: {e}")
                continue
        
        # Relatório
        arquivo = self.gerar_relatorio_braille()
        
        # Resumo
        print("\n" + "=" * 80)
        print("📊 RESUMO")
        print("=" * 80)
        
        com_texto = sum(1 for p in self.resultado['paginas'] if p['texto'])
        com_img = sum(1 for p in self.resultado['paginas'] if p['descricao_imagem'])
        
        print(f"  Páginas processadas: {len(self.resultado['paginas'])}")
        print(f"  Com texto extraído: {com_texto}")
        print(f"  Com descrição de imagem: {com_img}")
        print(f"\n  📄 Arquivo: {arquivo}")
        print("\n✅ Processamento concluído!")
        print("=" * 80)
        
        return arquivo


def main():
    if len(sys.argv) < 2:
        print("=" * 80)
        print("ANALISADOR COM GOOGLE GEMINI - GRATUITO")
        print("=" * 80)
        print("\n📖 Como obter API Key GRÁTIS:")
        print("   1. Acesse: https://makersuite.google.com/app/apikey")
        print("   2. Faça login com conta Google")
        print("   3. Clique 'Create API Key'")
        print("   4. Copie a chave (começa com 'AIza...')")
        print("\n📝 Configure:")
        print("   echo 'GEMINI_API_KEY=sua-chave' > .env")
        print("\n🚀 Use:")
        print(f"   python3 {sys.argv[0]} arquivo.pdf")
        print("\n💡 Gemini é GRATUITO:")
        print("   • 60 requisições/minuto")
        print("   • Melhor qualidade de descrição")
        print("   • Português nativo")
        print("\nExemplos:")
        print(f'   python3 {sys.argv[0]} "Miolo 6 ano PART1.pdf"')
        print(f'   python3 {sys.argv[0]} "livro.pdf" --paginas=1-5')
        print("=" * 80)
        sys.exit(1)
    
    arquivo = sys.argv[1]
    inicio, fim = 1, None
    api_key = None
    
    for arg in sys.argv[2:]:
        if arg.startswith('--paginas='):
            intervalo = arg.split('=')[1]
            if '-' in intervalo:
                i, f = intervalo.split('-')
                inicio, fim = int(i), int(f)
        elif arg.startswith('--key='):
            api_key = arg.split('=')[1]
    
    try:
        analisador = AnalisadorGemini(arquivo, api_key)
        analisador.processar_completo(inicio, fim)
    except KeyboardInterrupt:
        print("\n\n⚠️  Cancelado")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()