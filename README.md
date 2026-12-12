
# ServiceFlow

Sistema web de gerenciamento de ordens de serviço automotivo, desenvolvido como Projeto Integrador do curso de Análise e Desenvolvimento de Sistemas (ADS EAD) do Centro Universitário Mário Pontes Jucá (UMJ).

## Sobre o projeto

O ServiceFlow foi desenvolvido para atender às necessidades da empresa Dinei Peças e Serviços, especializada em chaveiro automotivo, travas, alarmes e vidros elétricos.

O objetivo é informatizar os processos da empresa, centralizando os registros e facilitando o gerenciamento dos atendimentos.

## Funcionalidades

- Autenticação administrativa.
- Painel de indicadores.
- Cadastro e gerenciamento de clientes.
- Cadastro e gerenciamento de veículos.
- Cadastro e gerenciamento de serviços.
- Criação e edição de ordens de serviço.
- Controle de pagamentos.
- Histórico de atendimentos.
- Impressão de ordens de serviço.
- Relatórios financeiros por período.
- Acompanhamento de serviços pelo cliente.
- Pesquisa e filtragem de registros.

## Tecnologias utilizadas

- Python 3.12
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Jinja2
- Flask-WTF
- Flask-Limiter
- Git e GitHub

## Instalação e execução

### Pré-requisitos

- Python 3.12
- Git
- Navegador web

Os comandos abaixo são destinados ao Windows, utilizando o PowerShell.

### 1. Clonar o repositório

```powershell
git clone https://github.com/richardpedr/serviceflow.git
cd serviceflow
```

O repositório é público e pode ser acessado sem autorização prévia.

### 2. Criar o ambiente virtual

```powershell
py -3.12 -m venv .venv
```

### 3. Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Gerar a chave de segurança

Execute somente na configuração inicial:

```powershell
.\.venv\Scripts\python.exe -c "import secrets; from pathlib import Path; Path('.secret_key').write_text(secrets.token_hex(32))"
```

### 5. Criar o banco de dados

```powershell
.\.venv\Scripts\python.exe banco.py
```

### 6. Criar o administrador

```powershell
.\.venv\Scripts\python.exe criar_admin.py
```

Defina uma senha segura quando solicitado.

### 7. Executar o sistema

```powershell
.\.venv\Scripts\python.exe app.py
```

Acesse no navegador:

http://127.0.0.1:5000

## Segurança

O sistema utiliza mecanismos de proteção, incluindo:

- Armazenamento de senhas com hash.
- Autenticação por sessão.
- Proteção CSRF.
- Consultas SQL parametrizadas.
- Limitação de tentativas de acesso.
- Restrição de acesso às páginas administrativas.

O banco de dados e as chaves de segurança não são enviados ao repositório.

A configuração apresentada é destinada ao ambiente local de desenvolvimento e demonstração. A disponibilização pública requer configurações adicionais e revisão de segurança.

## Situação do projeto

O sistema possui suas principais funcionalidades implementadas e está em fase de testes, documentação e validação junto à empresa beneficiada.

## Trabalhos futuros

- Controle de estoque.
- Aprimoramento da segurança.
- Hospedagem online.
- Novas funcionalidades conforme as necessidades da empresa.

## Integrantes

- Pedro Richard da Conceição Oliveira
- Flavio Lucas Tenorio Nicolau

## Informações acadêmicas

- Instituição: Centro Universitário Mário Pontes Jucá (UMJ).
- Curso: Análise e Desenvolvimento de Sistemas — EAD.
- Disciplina: Projeto Integrador.
- Professor: Márcio Lima.
- Período: 2026.2.

---

ServiceFlow — Projeto Integrador, 2026.

