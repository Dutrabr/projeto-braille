# 🚀 Guia Rápido - Começar em 5 Minutos
## 100% GRATUITO - Sem Custos!

## Passo 1: Instalar Ollama (1 min)

```bash
# Linux/Mac - um comando só!
curl -fsSL https://ollama.com/install.sh | sh

# Windows: baixar de https://ollama.com/download
```

## Passo 2: Baixar Modelo de IA (2 min)

```bash
# Modelo recomendado para descrição de imagens (~7GB)
ollama pull llama3.2-vision

# OU alternativa mais leve (~4.5GB)
ollama pull llava
```

## Passo 3: Instalar Dependências Python (1 min)

```bash
# Bibliotecas Python
pip install pdfplumber pypdf pdf2image pytesseract Pillow --break-system-packages

# Ferramentas do sistema (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install -y poppler-utils tesseract-ocr tesseract-ocr-por
```

## Passo 4: Iniciar Ollama (5 segundos)

```bash
# Em um terminal separado (deixar rodando)
ollama serve
```

## Passo 5: Executar Análise (1 min)

### Opção A: Linha de Comando (Mais Simples)

```bash
python analisador_gratuito.py seu_livro.pdf
```

Pronto! O arquivo `seu_livro_braille.txt` será criado - **GRÁTIS!**

### Opção B: Código Python (Mais Controle)

```python
from analisador_gratuito import AnalisadorPDFGratuito

# Criar e executar
analisador = AnalisadorPDFGratuito("seu_livro.pdf")
analisador.analisar_para_braille(modelo='llama3.2-vision')
analisador.gerar_relatorio_braille()
```

## ✅ Verificar Resultado

Abra o arquivo gerado `seu_livro_braille.txt` e veja:
- ✅ Texto extraído do PDF
- ✅ Descrições detalhadas das imagens (feitas pela IA local)
- ✅ Formatação pronta para Braille
- ✅ **Tudo GRÁTIS e offline!**

## 🎯 Casos Comuns

### Livro Escolar com Imagens

```bash
python analisador_gratuito.py apostila.pdf --detalhamento=alto
```

### Documento Simples (Sem Imagens Complexas)

```bash
python analisador_gratuito.py documento.pdf --detalhamento=medio
```

### Processar Vários Arquivos

```python
from pathlib import Path
from analisador_gratuito import AnalisadorPDFGratuito

for pdf in Path(".").glob("*.pdf"):
    analisador = AnalisadorPDFGratuito(pdf)
    analisador.analisar_para_braille()
    analisador.gerar_relatorio_braille(f"{pdf.stem}_braille.txt")
```

## 🆘 Problemas?

### Ollama não instalado
```bash
# Instalar
curl -fsSL https://ollama.com/install.sh | sh
```

### Modelo não encontrado
```bash
# Verificar modelos instalados
ollama list

# Baixar modelo
ollama pull llama3.2-vision
```

### Ollama não está rodando
```bash
# Iniciar Ollama em outro terminal
ollama serve
```

### Tesseract não encontrado
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-por
```

### Muito lento
- Use modelo mais rápido: `--modelo=bakllava`
- Reduza detalhamento: `--detalhamento=medio`
- Reduza DPI: `--dpi=200`

## 💡 Modelos Disponíveis (Todos Grátis!)

```bash
# Melhor qualidade (recomendado)
ollama pull llama3.2-vision

# Boa qualidade, mais rápido
ollama pull llava

# Mais rápido ainda
ollama pull bakllava
```

## 📚 Documentação Completa

- `README_GRATUITO.md` - Guia completo da versão gratuita
- `GUIA_OLLAMA_GRATUITO.md` - Detalhes do Ollama
- `exemplos_gratuito.py` - 9 exemplos práticos
- `analisador_gratuito.py` - Código fonte

## 💡 Dica Pro

Para melhor qualidade em material didático:

```bash
python analisador_gratuito.py livro.pdf --detalhamento=alto --modelo=llama3.2-vision --dpi=400
```

## 💰 Custo Total

**R$ 0,00** - Completamente GRATUITO! ✅

Nenhuma API paga, nenhum custo mensal, use à vontade!

---

**Pronto para começar!** 🎉
