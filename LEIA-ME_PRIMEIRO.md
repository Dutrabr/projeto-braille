# 📖 ANALISADOR DE PDF PARA BRAILLE

## 💰 100% GRATUITO | 🔒 OFFLINE | ♿ ACESSÍVEL

Sistema completo para converter PDFs em Braille com **descrições inteligentes de imagens usando IA**.

---

## 🎯 COMECE AQUI - VERSÃO GRATUITA (RECOMENDADA)

### ⭐ Arquivos Principais

1. **`analisador_gratuito.py`** ⭐ - Sistema completo GRATUITO
2. **`README_GRATUITO.md`** ⭐ - Documentação completa
3. **`GUIA_OLLAMA_GRATUITO.md`** ⭐ - Guia de instalação
4. **`exemplos_gratuito.py`** - 9 exemplos práticos

### 🚀 Início Rápido (5 minutos)

```bash
# 1. Instalar Ollama (IA local gratuita)
curl -fsSL https://ollama.com/install.sh | sh

# 2. Baixar modelo de visão (~7GB)
ollama pull llama3.2-vision

# 3. Iniciar Ollama (deixar rodando)
ollama serve

# 4. Processar seu PDF
python analisador_gratuito.py seu_livro.pdf
```

**Pronto! Custo: R$ 0,00** ✅

---

## 📚 Estrutura dos Arquivos

### 🆓 VERSÃO GRATUITA (USE ESTA!)

| Arquivo | Descrição |
|---------|-----------|
| `analisador_gratuito.py` | ⭐ Sistema completo com Ollama (IA local) |
| `README_GRATUITO.md` | ⭐ Documentação completa da versão gratuita |
| `GUIA_OLLAMA_GRATUITO.md` | ⭐ Como instalar e usar Ollama |
| `exemplos_gratuito.py` | 9 exemplos práticos |

**✅ Vantagens:**
- 💰 ZERO custos
- 🔒 100% offline
- 🚀 Ilimitado
- 🔐 Privacidade total

### 💳 Versão com API (Opcional - Paga)

| Arquivo | Descrição |
|---------|-----------|
| `analisador_braille.py` | Sistema com API Anthropic (requer pagamento) |
| `README_BRAILLE.md` | Documentação da versão API |
| `exemplos_braille.py` | Exemplos da versão API |

**⚠️ Desvantagens:**
- 💰 Custa ~$0.008 por página
- 🌐 Requer internet
- 🔑 Precisa de API key

### 📄 Versão Básica (Sem IA)

| Arquivo | Descrição |
|---------|-----------|
| `analisador_pdf.py` | Apenas OCR, sem descrição de imagens |
| `README.md` | Documentação básica |
| `exemplo_uso.py` | Exemplos básicos |

**⚠️ Limitações:**
- ❌ Não descreve imagens
- ⚠️ Acessibilidade limitada

### 📚 Documentação Geral

| Arquivo | Descrição |
|---------|-----------|
| `INICIO_RAPIDO.md` | Comece em 5 minutos (versão gratuita) |
| `COMPARACAO_OCR_vs_IA.md` | Entenda a diferença OCR vs IA |
| `instalar_dependencias.sh` | Script de instalação |

---

## 🎯 Qual Versão Usar?

### ✅ RECOMENDADO: Versão Gratuita (Ollama)

**Use se você:**
- ✅ Não quer pagar nada
- ✅ Quer privacidade total (dados não saem do PC)
- ✅ Tem 8GB+ RAM
- ✅ Pode esperar ~30-60s por página
- ✅ Quer usar sem internet

**Comece com:** `analisador_gratuito.py`

### ⚠️ Versão API (Não Recomendada)

**Use APENAS se:**
- 💰 Pode pagar (~$8 por 1000 páginas)
- ⚡ Precisa de velocidade máxima
- 🌐 Sempre tem internet
- 💻 Tem PC mais fraco (<8GB RAM)

**Comece com:** `analisador_braille.py`

### ❌ Versão Básica (Não Recomendada para Braille)

**Use APENAS se:**
- ❌ Não pode instalar Ollama
- ❌ Seu PDF não tem imagens complexas
- ⚠️ Acessibilidade limitada é aceitável

**Comece com:** `analisador_pdf.py`

---

## 📖 Guias de Leitura

### 1️⃣ Para Iniciantes (Primeira Vez)

1. Leia: `README_GRATUITO.md` (visão geral)
2. Siga: `GUIA_OLLAMA_GRATUITO.md` (instalação)
3. Teste: `analisador_gratuito.py seu_pdf.pdf`
4. Explore: `exemplos_gratuito.py` (9 exemplos)

### 2️⃣ Para Usuários Experientes

1. Instale Ollama: `curl -fsSL https://ollama.com/install.sh | sh`
2. Baixe modelo: `ollama pull llama3.2-vision`
3. Execute: `python analisador_gratuito.py livro.pdf`

### 3️⃣ Para Entender a Tecnologia

1. Leia: `COMPARACAO_OCR_vs_IA.md`
2. Veja diferença entre OCR simples e IA
3. Entenda por que IA é melhor para Braille

---

## 💡 Perguntas Frequentes

### Preciso pagar alguma coisa?

**NÃO!** A versão gratuita (`analisador_gratuito.py`) é 100% grátis.

### Precisa de internet?

**NÃO!** Depois de instalar o Ollama e baixar o modelo, funciona 100% offline.

### Qual a diferença para a versão paga?

A versão paga é ~10% mais precisa e 2-3x mais rápida, mas custa dinheiro. 
**A versão gratuita é excelente!**

### Qual modelo Ollama usar?

- **llama3.2-vision** - Melhor qualidade (recomendado)
- **llava** - Bom equilíbrio velocidade/qualidade  
- **bakllava** - Mais rápido

### Meu PC aguenta?

Precisa de:
- **Mínimo**: 8GB RAM, 10GB espaço
- **Recomendado**: 16GB RAM, 20GB espaço, GPU NVIDIA

### Quanto tempo demora?

- Com **CPU**: 30-60 segundos por página
- Com **GPU**: 10-20 segundos por página

---

## 🚀 Início Rápido Completo

```bash
# === INSTALAÇÃO (primeira vez) ===

# 1. Instalar Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Baixar modelo
ollama pull llama3.2-vision

# 3. Instalar Python deps
pip install pdfplumber pypdf pdf2image pytesseract Pillow --break-system-packages

# 4. Instalar ferramentas do sistema
sudo apt-get install poppler-utils tesseract-ocr tesseract-ocr-por

# === USO (toda vez) ===

# 1. Iniciar Ollama (terminal separado)
ollama serve

# 2. Processar PDF
python analisador_gratuito.py livro.pdf

# 3. Ver resultado
cat livro_braille.txt
```

---

## 📊 Comparação Rápida

| Feature | Gratuita (Ollama) | API Paga | Básica (OCR) |
|---------|-------------------|----------|--------------|
| **Custo** | ✅ R$ 0 | 💰 ~R$ 40/1000 pág | ✅ R$ 0 |
| **Internet** | ❌ Não precisa | ✅ Precisa | ❌ Não precisa |
| **Descreve imagens** | ✅ Sim | ✅ Sim | ❌ Não |
| **Qualidade IA** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ❌ N/A |
| **Velocidade** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Acessibilidade** | ✅ Completa | ✅ Completa | ⚠️ Limitada |

**Recomendação: Use a versão GRATUITA!** ⭐

---

## 🎓 Ideal Para

- 📚 Escolas para deficientes visuais
- 🏛️ Bibliotecas públicas
- 🏢 ONGs de acessibilidade
- 👨‍🏫 Professores e educadores
- 📖 Produção de livros em Braille
- 🏥 Instituições de saúde
- 🏛️ Órgãos governamentais

---

## 🤝 Suporte

- 📖 Leia a documentação nos arquivos README
- 💬 Veja exemplos práticos nos arquivos de exemplo
- 🔧 Siga os guias de solução de problemas

---

## ⚡ Ação Rápida

**Quer começar AGORA?**

1. Abra: `README_GRATUITO.md`
2. Siga: `GUIA_OLLAMA_GRATUITO.md`
3. Execute: `analisador_gratuito.py`

**Custo total: R$ 0,00** 💰✅

---

**Desenvolvido com ♿ para promover acessibilidade universal**

*Sistema 100% gratuito e de código aberto*
