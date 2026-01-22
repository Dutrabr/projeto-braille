# 🆓 Analisador de PDF para Braille - VERSÃO GRATUITA

## 💰 100% GRATUITO | 🔒 100% OFFLINE | 🚀 SEM LIMITES

Sistema completo para converter PDFs em Braille com **descrições inteligentes de imagens usando IA LOCAL** (Ollama).

**ZERO CUSTOS** - Não precisa de API paga ou internet!

---

## 🌟 Por Que Esta Versão?

| Característica | API Paga | **IA Local (Esta versão)** |
|----------------|----------|----------------------------|
| **Custo** | $0.008/página | ✅ **GRÁTIS** |
| **Internet** | Obrigatória | ✅ **Offline** |
| **Privacidade** | Dados na nuvem | ✅ **100% local** |
| **Limites** | Rate limits | ✅ **Ilimitado** |
| **Setup** | API key | ✅ **Simples** |

---

## 🎯 Funcionalidades

- ✅ **Extração de texto** direto do PDF
- ✅ **OCR gratuito** (Tesseract) para imagens
- 🤖 **IA Local** (Ollama) para descrever imagens
- ✅ **3 níveis de detalhamento** (básico, médio, alto)
- ✅ **Múltiplos modelos** de IA disponíveis
- ✅ **Processamento em lote**
- ✅ **100% offline** após instalação
- ✅ **Relatórios formatados** para Braille

---

## 📦 Instalação Rápida (5 minutos)

### 1. Instalar Ollama

```bash
# Linux/Mac - um comando só!
curl -fsSL https://ollama.com/install.sh | sh

# Windows: baixar de https://ollama.com/download
```

### 2. Baixar Modelo de Visão

```bash
# Modelo recomendado (~7GB)
ollama pull llama3.2-vision

# OU alternativa mais rápida (~4.5GB)
ollama pull llava
```

### 3. Dependências Python

```bash
pip install pdfplumber pypdf pdf2image pytesseract Pillow --break-system-packages

# Linux/Ubuntu
sudo apt-get install poppler-utils tesseract-ocr tesseract-ocr-por
```

### 4. Iniciar Ollama

```bash
# Em um terminal separado (deixar rodando)
ollama serve
```

---

## 🚀 Uso Rápido

### Linha de Comando

```bash
# Análise completa
python analisador_gratuito.py livro.pdf

# Com modelo específico
python analisador_gratuito.py livro.pdf --modelo=llava

# Processamento rápido
python analisador_gratuito.py doc.pdf --detalhamento=medio --modelo=bakllava
```

### Código Python

```python
from analisador_gratuito import AnalisadorPDFGratuito

# Criar analisador
analisador = AnalisadorPDFGratuito("livro.pdf")

# Análise completa GRATUITA
analisador.analisar_para_braille(
    usar_ocr=True,
    usar_ia=True,
    detalhamento='alto',
    modelo='llama3.2-vision'
)

# Gerar relatório
analisador.gerar_relatorio_braille()
```

---

## 🤖 Modelos Disponíveis

### 🥇 llama3.2-vision (Recomendado)
- **Tamanho**: ~7GB
- **Qualidade**: ⭐⭐⭐⭐⭐
- **Velocidade**: Boa
- **Idioma**: Português ✅
- **Uso**: Material didático, documentos técnicos

```bash
ollama pull llama3.2-vision
python analisador_gratuito.py livro.pdf --modelo=llama3.2-vision
```

### 🥈 llava
- **Tamanho**: ~4.5GB
- **Qualidade**: ⭐⭐⭐⭐
- **Velocidade**: Rápida
- **Idioma**: Melhor em inglês
- **Uso**: Uso geral, balanço velocidade/qualidade

```bash
ollama pull llava
python analisador_gratuito.py livro.pdf --modelo=llava
```

### 🥉 bakllava (Mais Rápido)
- **Tamanho**: ~4.5GB
- **Qualidade**: ⭐⭐⭐
- **Velocidade**: Muito rápida
- **Idioma**: Básico
- **Uso**: Processar muitos PDFs, máquinas mais fracas

```bash
ollama pull bakllava
python analisador_gratuito.py livro.pdf --modelo=bakllava
```

---

## 🎚️ Níveis de Detalhamento

### Básico
```bash
python analisador_gratuito.py doc.pdf --detalhamento=basico
```
- Descrição simples e direta
- Mais rápido
- Ideal para: documentos simples

### Médio (Padrão)
```bash
python analisador_gratuito.py doc.pdf --detalhamento=medio
```
- Descrição estruturada
- Bom balanço
- Ideal para: uso geral

### Alto (Recomendado para Braille)
```bash
python analisador_gratuito.py doc.pdf --detalhamento=alto
```
- Descrição MUITO detalhada
- Máxima acessibilidade
- Ideal para: material didático, livros

---

## 📊 Performance

| Configuração | Tempo/Página | Uso RAM | Qualidade |
|--------------|--------------|---------|-----------|
| bakllava + básico | ~15-20s | ~4GB | ⭐⭐⭐ |
| llava + médio | ~30-40s | ~5GB | ⭐⭐⭐⭐ |
| llama3.2 + alto | ~45-60s | ~6GB | ⭐⭐⭐⭐⭐ |

*Com CPU. GPU acelera 3-5x!*

---

## 💻 Requisitos

### Mínimo
- **RAM**: 8GB
- **Espaço**: 10GB
- **CPU**: Qualquer moderno
- **GPU**: Opcional

### Recomendado
- **RAM**: 16GB+
- **Espaço**: 20GB+
- **CPU**: i5/Ryzen 5+
- **GPU**: NVIDIA 6GB+ (acelera muito!)

---

## 📝 Exemplos Práticos

### Exemplo 1: Livro Escolar
```python
analisador = AnalisadorPDFGratuito("matematica.pdf")
analisador.analisar_para_braille(
    detalhamento='alto',
    modelo='llama3.2-vision',
    dpi=400
)
analisador.gerar_relatorio_braille()
```

### Exemplo 2: Processar Lote
```python
from pathlib import Path

for pdf in Path("livros").glob("*.pdf"):
    analisador = AnalisadorPDFGratuito(pdf)
    analisador.analisar_para_braille(modelo='llava')
    analisador.gerar_relatorio_braille(f"braille/{pdf.stem}.txt")
```

### Exemplo 3: Apenas OCR (sem IA)
```python
analisador = AnalisadorPDFGratuito("documento.pdf")
analisador.analisar_para_braille(usar_ia=False)
analisador.gerar_relatorio_braille()
```

---

## 🔧 Solução de Problemas

### Ollama não encontrado
```bash
# Verificar instalação
ollama --version

# Instalar se necessário
curl -fsSL https://ollama.com/install.sh | sh
```

### Modelo não instalado
```bash
# Listar modelos
ollama list

# Instalar modelo
ollama pull llama3.2-vision
```

### Ollama não está rodando
```bash
# Iniciar Ollama
ollama serve

# Ou em background
nohup ollama serve > /dev/null 2>&1 &
```

### Erro de memória
```bash
# Use modelo menor
python analisador_gratuito.py doc.pdf --modelo=bakllava

# Reduza DPI
python analisador_gratuito.py doc.pdf --dpi=200
```

### Muito lento
1. Use modelo mais rápido: `bakllava`
2. Reduza detalhamento: `--detalhamento=medio`
3. Reduza DPI: `--dpi=200`
4. Use GPU se disponível

---

## 🎯 Casos de Uso

### 1. Escola para Deficientes Visuais
```bash
# Processar apostilas
for apostila in apostilas/*.pdf; do
    python analisador_gratuito.py "$apostila" --detalhamento=alto
done
```

### 2. Biblioteca Pública
```bash
# Converter acervo
python analisador_gratuito.py livro.pdf --modelo=llama3.2-vision
```

### 3. Material Didático
```bash
# Alta qualidade
python analisador_gratuito.py manual.pdf --detalhamento=alto --dpi=400
```

---

## 📄 Formato do Relatório

```
================================================================================
DOCUMENTO ADAPTADO PARA BRAILLE
Sistema: IA Local Gratuita (Ollama)
================================================================================

Título: Introdução à Matemática
Autor: Prof. João Silva
...

================================================================================
PÁGINA 1
================================================================================

[TEXTO DO DOCUMENTO]
Capítulo 1: Equações do Primeiro Grau
...

--------------------------------------------------------------------------------
[DESCRIÇÃO DA IMAGEM - IA LOCAL]
Modelo: llama3.2-vision

Esta imagem apresenta um gráfico cartesiano mostrando uma função linear.
O eixo horizontal (X) vai de -5 a 5, e o eixo vertical (Y) também de -5 a 5.
Uma linha reta azul atravessa o gráfico, passando pelos pontos (-2, -3) 
e (3, 2), indicando uma função com coeficiente angular positivo...
[continua com descrição detalhada]
--------------------------------------------------------------------------------
```

---

## 🆚 Comparação com Versão Paga

| Feature | Versão Gratuita | Versão API |
|---------|----------------|------------|
| **Custo** | ✅ Grátis | 💰 ~$0.008/pág |
| **Setup** | Instalar Ollama | API Key |
| **Internet** | ❌ Offline | ✅ Necessária |
| **Privacidade** | ✅ 100% local | ⚠️ Nuvem |
| **Velocidade** | ⚠️ Mais lento | ✅ Rápida |
| **Qualidade** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Limites** | ❌ Nenhum | ⚠️ Rate limit |

**Conclusão**: Use a versão gratuita! A diferença de qualidade é pequena, mas você tem controle total e zero custos.

---

## 🌐 Recursos

- **Ollama**: https://ollama.com
- **Modelos**: https://ollama.com/library
- **GitHub**: https://github.com/ollama/ollama
- **Documentação**: Ver `GUIA_OLLAMA_GRATUITO.md`
- **Exemplos**: Ver `exemplos_gratuito.py`

---

## ✅ Checklist de Instalação

- [ ] Ollama instalado (`ollama --version`)
- [ ] Modelo baixado (`ollama list`)
- [ ] Ollama rodando (`ollama serve`)
- [ ] Dependências Python instaladas
- [ ] Tesseract instalado
- [ ] Testado com PDF de exemplo

---

## 🎉 Comece Agora!

```bash
# 1. Instalar Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Baixar modelo
ollama pull llama3.2-vision

# 3. Iniciar Ollama (outro terminal)
ollama serve

# 4. Processar seu primeiro PDF
python analisador_gratuito.py seu_livro.pdf

# 5. Ver resultado
cat seu_livro_braille.txt
```

---

## 💡 Dicas Pro

### Acelerar Processamento
- Use GPU NVIDIA (detectada automaticamente)
- Use `bakllava` para velocidade
- Reduza DPI para 200-250

### Melhorar Qualidade
- Use `llama3.2-vision`
- Use `detalhamento=alto`
- Aumente DPI para 400

### Economizar Recursos
- Feche outros programas
- Use `detalhamento=medio`
- Processe em horários de baixo uso

---

## 🤝 Contribua

Este é um projeto open-source focado em acessibilidade!

- Reporte bugs
- Sugira melhorias
- Compartilhe com quem precisa

---

**Desenvolvido com ♿ para promover acessibilidade**

**Custo Total: R$ 0,00** 💰✅

---

*Última atualização: Dezembro 2024*
