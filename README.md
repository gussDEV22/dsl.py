```markdown
# 🐍 dsl.py

> Ferramenta em Python para clonar e baixar sites completos para uso legalizado (backup, arquivamento offline, análise e desenvolvimento).

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Ativo-brightgreen)
![Repo](https://img.shields.io/badge/Repo-gussDEV22%2Fdsl.py-black)

---

## 📖 Sobre o Projeto

O **dsl.py** é uma ferramenta desenvolvida em Python que permite **clonar sites completos** e **baixá-los para uso offline**. Ideal para:

- 📦 **Backups** de sites próprios ou autorizados
- 📚 **Arquivamento** de conteúdo para consulta offline
- 🔍 **Análise** de estrutura de páginas
- 🛠️ **Desenvolvimento** e testes em ambiente local
- 🎓 **Estudos** e aprendizado

> ⚠️ **Aviso Legal:** Esta ferramenta deve ser utilizada **apenas** em sites próprios ou com **autorização explícita** do proprietário. O uso indevido pode violar direitos autorais e leis de propriedade intelectual. O autor não se responsabiliza pelo uso indevido.

---

## ✨ Funcionalidades

- ✅ Clonagem completa de sites (HTML, CSS, JS, imagens, fontes)
- ✅ Download de páginas individuais ou sites inteiros
- ✅ Definição de **profundidade máxima** de links (endpoint)
- ✅ Suporte a **múltiplos protocolos** (HTTP/HTTPS)
- ✅ Preservação da estrutura de diretórios original
- ✅ Filtros por tipo de arquivo
- ✅ Requisições assíncronas para maior velocidade
- ✅ Barra de progresso e logs detalhados
- ✅ Configuração via arquivo ou linha de comando

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip instalado

### Passos

```bash
# Clone o repositório
git clone https://github.com/gussDEV22/dsl.py.git
cd dsl.py

# Crie um ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Instale as dependências
pip install -r requirements.txt
```

---

🎯 Uso

Uso básico

```bash
python dsl.py https://exemplo.com
```

Exemplos avançados

Definir diretório de saída:

```bash
python dsl.py https://exemplo.com -o ./meu_site
```

Limitar profundidade de links (endpoint):

```bash
python dsl.py https://exemplo.com --depth 3
```

Baixar apenas uma página específica:

```bash
python dsl.py https://exemplo.com/pagina --single
```

Filtrar por tipos de arquivo:

```bash
python dsl.py https://exemplo.com --extensions html,css,js,png,jpg
```

Modo assíncrono (mais rápido):

```bash
python dsl.py https://exemplo.com --async --workers 10
```

---

⚙️ Parâmetros Disponíveis

Parâmetro Descrição Padrão
url URL do site a ser clonado (obrigatório) —
-o, --output Diretório de destino ./downloads
-d, --depth Profundidade máxima de links (endpoint) 2
--single Baixa apenas a página informada False
--extensions Extensões permitidas (separadas por vírgula) Todas
--async Ativa modo assíncrono False
-w, --workers Número de workers assíncronos 5
--timeout Timeout das requisições (segundos) 30
--user-agent User-Agent customizado Padrão
-v, --verbose Modo verboso (mais logs) False

---

📁 Estrutura do Projeto

```
dsl.py/
├── dsl.py                 # Script principal
├── requirements.txt       # Dependências
├── README.md              # Este arquivo
├── LICENSE                # Licença
├── config/
│   └── default.yaml       # Configurações padrão
├── core/
│   ├── downloader.py      # Lógica de download
│   ├── parser.py          # Parser de HTML/links
│   └── utils.py           # Utilitários
└── tests/
    └── test_downloader.py # Testes unitários
```

⚠️ Ajuste a estrutura acima conforme os arquivos reais do seu repositório.

---

🧩 Exemplo de Saída

```
[INFO] Iniciando clone de https://exemplo.com
[INFO] Profundidade máxima: 2
[INFO] Diretório de saída: ./downloads/exemplo.com
[████████████████████] 100% - 42 arquivos baixados
[SUCCESS] Site clonado com sucesso em ./downloads/exemplo.com
```

---

🛡️ Uso Legal e Ético

Esta ferramenta foi criada com o objetivo de facilitar backups e aprendizado. Ao utilizá-la, você concorda que:

1. Só irá clonar sites que você possui ou tem permissão para tal.
2. Não irá redistribuir, vender ou plagiar conteúdo de terceiros.
3. Respeitará os Termos de Serviço e o robots.txt dos sites acessados.
4. Assumirá total responsabilidade pelo uso da ferramenta.

O autor não se responsabiliza por qualquer uso indevido ou ilegal.

---

🤝 Contribuindo

Contribuições são bem-vindas!

1. Faça um fork do projeto
2. Crie uma branch: git checkout -b feature/minha-feature
3. Commit suas mudanças: git commit -m 'Adiciona nova feature'
4. Push: git push origin feature/minha-feature
5. Abra um Pull Request

---

📄 Licença

Distribuído sob a licença MIT. Veja o arquivo LICENSE para mais informações.

---

📬 Contato

· Autor: Gustavo (gussDEV22)
· GitHub: @gussDEV22
· Repositório: dsl.py

---

⭐ Agradecimentos

· À comunidade Python
· A todos que contribuírem para o projeto

---

Lembre-se: clonar sites sem autorização é ilegal. Use com responsabilidade. 🛡️

```
