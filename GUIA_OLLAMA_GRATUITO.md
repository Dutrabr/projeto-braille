# 🆓 Guia Completo - Versão 100% GRATUITA

## 🎯 Solução: IA Local com Ollama

Não precisa pagar nada! Use **Ollama** - IA que roda no seu computador, totalmente **OFFLINE e GRATUITA**.

## 📦 1. Instalar Ollama

### Linux/Mac

```bash
# Um comando só!
curl -fsSL https://ollama.com/install.sh | sh
```

### Windows

1. Baixe: https://ollama.com/download/windows
2. Execute o instalador
3. Pronto!

### Verificar Instalação

```bash
ollama --version
# Deve mostrar algo como: ollama version is 0.x.x
```

## 🤖 2. Instalar Modelo de Visão

Você precisa de um modelo que "veja" imagens. Recomendamos:

### Opção 1: Llama 3.2 Vision (Recomendado)

```bash
ollama pull llama3.2-vision
```

- ✅ **Tamanho**: ~7GB
- ✅ **Qualidade**: Excelente
- ✅ **Velocidade**: Boa
- ✅ **Idioma**: Português OK

### Opção 2: LLaVA (Alternativa menor)

```bash
ollama pull llava
```

- ✅ **Tamanho**: ~4.5GB
- ✅ **Qualidade**: Muito boa
- ✅ **Velocidade**: Rápida
- ⚠️ **Idioma**: Melhor em inglês

### Opção 3: BakLLaVA (Rápida)

```bash
ollama pull bakllava
```

- ✅ **Tamanho**: ~4.5GB
- ✅ **Velocidade**: Muito rápida
- ⚠️ **Qualidade**: Boa (um pouco inferior)

### Verificar Modelos Instalados

```bash
ollama list
```

## 🚀 3. Iniciar Ollama

```bash
# Iniciar servidor (deixar rodando)
ollama serve
```

**Dica**: Abra um terminal separado para deixar o Ollama rodando em background.

## 📝 4. Usar o Analisador Gratuito

### Instalação Rápida

```bash
# Dependências Python
pip install pdfplumber pypdf pdf2image pytesseract Pillow --break-system-packages

# Ferramentas do sistema
sudo apt-get install poppler-utils tesseract-ocr tesseract-ocr-por
```

### Uso Básico

```bash
# Análise completa
python analisador_gratuito.py livro.pdf

# Com modelo específico
python analisador_gratuito.py livro.pdf --modelo=llava

# Sem IA (apenas OCR)
python analisador_gratuito.py livro.pdf --sem-ia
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
    modelo='llama3.2-vision'  # ou 'llava', 'bakllava'
)

# Gerar relatório
analisador.gerar_relatorio_braille("livro_braille.txt")
```

## 💻 Requisitos de Sistema

### Mínimo
- **RAM**: 8GB
- **Espaço**: 10GB livres
- **CPU**: Qualquer processador moderno
- **GPU**: Não obrigatória (mas ajuda)

### Recomendado
- **RAM**: 16GB+
- **Espaço**: 20GB+
- **GPU**: NVIDIA com 6GB+ VRAM (opcional)

## ⚡ Performance

| Modelo | Tempo/Página* | Qualidade | RAM Usada |
|--------|---------------|-----------|-----------|
| llama3.2-vision | ~30-60s | ⭐⭐⭐⭐⭐ | ~6GB |
| llava | ~20-40s | ⭐⭐⭐⭐ | ~5GB |
| bakllava | ~15-30s | ⭐⭐⭐ | ~5GB |

*Tempos aproximados em CPU. Com GPU é 3-5x mais rápido!

## 🎓 Exemplos Práticos

### 1. Livro Escolar

```bash
python analisador_gratuito.py matematica.pdf --detalhamento=alto
```

### 2. Processar Vários PDFs

```bash
for pdf in *.pdf; do
    python analisador_gratuito.py "$pdf"
done
```

### 3. Com Modelo Rápido

```bash
python analisador_gratuito.py manual.pdf --modelo=bakllava --detalhamento=medio
```

## 🔧 Solução de Problemas

### Ollama não inicia

```bash
# Verificar se já está rodando
ps aux | grep ollama

# Matar processos anteriores
pkill ollama

# Iniciar novamente
ollama serve
```

### Modelo não encontrado

```bash
# Listar modelos instalados
ollama list

# Instalar modelo
ollama pull llama3.2-vision
```

### Erro de memória

1. Use modelo menor: `--modelo=bakllava`
2. Reduza DPI: `--dpi=200`
3. Feche outros programas

### Muito lento

1. Use modelo mais rápido: `bakllava`
2. Reduza detalhamento: `--detalhamento=medio`
3. Instale em máquina com GPU

## 📊 Comparação: API Paga vs IA Local

| Aspecto | API Anthropic | Ollama (Local) |
|---------|---------------|----------------|
| **Custo** | 💰 $0.008/página | ✅ GRÁTIS |
| **Internet** | ⚠️ Obrigatória | ✅ Offline |
| **Privacidade** | ⚠️ Dados na nuvem | ✅ 100% local |
| **Velocidade** | ⚡ Rápida | ⚠️ Mais lenta |
| **Qualidade** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Limite** | ⚠️ Rate limits | ✅ Ilimitado |

## 💡 Dicas Pro

### Acelerar com GPU

Se você tem NVIDIA GPU:

```bash
# Ollama usa GPU automaticamente
# Verifique se está usando:
nvidia-smi
```

### Processar em Lote

```python
from pathlib import Path
from analisador_gratuito import AnalisadorPDFGratuito

for pdf in Path("livros").glob("*.pdf"):
    analisador = AnalisadorPDFGratuito(pdf)
    analisador.analisar_para_braille(modelo='llava')
    analisador.gerar_relatorio_braille(f"braille/{pdf.stem}.txt")
```

### Usar Outro Modelo

```bash
# Ver modelos disponíveis
ollama list

# Experimente outros modelos de visão
ollama pull llava:13b
python analisador_gratuito.py livro.pdf --modelo=llava:13b
```

## 🌐 Modelos Disponíveis

Veja mais em: https://ollama.com/library

| Modelo | Tamanho | Descrição |
|--------|---------|-----------|
| llama3.2-vision | 7GB | Melhor geral |
| llava | 4.5GB | Boa alternativa |
| llava:13b | 8GB | Mais preciso |
| llava:34b | 20GB | Máxima qualidade |
| bakllava | 4.5GB | Mais rápido |

## 🎯 Quando Usar Qual Modelo?

### llama3.2-vision
- ✅ Material didático
- ✅ Documentos técnicos
- ✅ Português
- ✅ Melhor custo-benefício

### llava
- ✅ Uso geral
- ✅ Boa velocidade
- ⚠️ Melhor em inglês

### bakllava
- ✅ Processar muitos PDFs
- ✅ Máquinas mais fracas
- ✅ Descrições simples

## 📚 Recursos Adicionais

- **Ollama**: https://ollama.com
- **Modelos**: https://ollama.com/library
- **GitHub**: https://github.com/ollama/ollama
- **Discord**: https://discord.gg/ollama

## ✅ Checklist Final

- [ ] Ollama instalado (`ollama --version`)
- [ ] Modelo baixado (`ollama list`)
- [ ] Servidor rodando (`ollama serve`)
- [ ] Dependências Python instaladas
- [ ] Tesseract instalado
- [ ] Testado com PDF pequeno

## 🎉 Pronto!

Agora você tem um sistema **100% GRATUITO** para converter PDFs em Braille com descrições inteligentes de imagens!

**Custo total: R$ 0,00** 💰✅

---

**Dúvidas?** Consulte a documentação do Ollama ou abra uma issue!
