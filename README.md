# Contrato-Fácil

![Python](https://img.shields.io/badge/python-3.12-blue)
![GTK](https://img.shields.io/badge/GTK-3.0-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## Descrição

**Contrato-Fácil** é uma aplicação desktop em Python com interface GTK, projetada para gerar contratos em PDF de forma rápida e automatizada.  

Ideal para quem precisa criar contratos padronizados e armazená-los facilmente, com foco em simplicidade e usabilidade.

---

## Funcionalidades

- Cadastro de informações de clientes e contratos via formulário GTK.
- Geração automática de contratos em PDF.
- Limpeza automática do formulário após salvar.
- Compatível com Linux (Ubuntu/Debian).
- Salva os PDFs na pasta atual de execução (pode ser ajustado para Downloads).

---

## Tecnologias Utilizadas

- **Python 3.12**
- **GTK 3.0** (PyGObject)
- **ReportLab** (geração de PDFs)
- **SQLite** (banco de dados leve para armazenamento local)
- **Docker / Virtualenv** (opcional para ambiente isolado)

---

## Instalação e Execução

### 1 Clonar o repositorio
```bash
git clone https://github.com/seu-usuario/contrato-facil.git
cd contrato-facil/app
```
---
### 2 Criar ambiente virtual
```
python3 -m venv venv
source venv/bin/activate

```
---
### 3 Instalar dependências
```
pip install -r ../requirements.txt
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0

```
---

### 4 Executar o sistema

```
python main.py

```
---
Observação: O PDF será gerado no diretório de execução.

### Estrutura do Projeto
```
contrato-facil/
├── app/
│   ├── main.py           # Interface GTK e lógica de formulário
│   ├── pdf_generator.py  # Geração de PDFs
│   └── database.py       # Banco SQLite
├── contrato-facil.deb    # Opcional: pacote Debian
├── requirements.txt      # Dependências do Python
└── README.md             # Este arquivo

```
---

### Próximos Passos / Melhorias Futuras

* Salvar PDFs diretamente na pasta Downloads.

* Criar instalação .deb totalmente funcional.

* Adicionar autenticação ou múltiplos modelos de contrato.

* Interface gráfica mais avançada com pré-visualização de PDF.
---

Autor

Everton Narciso 

---
