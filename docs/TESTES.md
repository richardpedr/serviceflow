
# ServiceFlow — Relatório de Testes

## 1. Identificação

- Projeto: ServiceFlow
- Data dos testes: 11/12/2026
- Responsável pela execução: Pedro Richard da Conceição Oliveira
- Tipo de teste: funcional e instalação
- Ambiente: local, com dados fictícios

## 2. Objetivo

Verificar o funcionamento das principais funcionalidades do sistema e a possibilidade de instalação a partir do repositório GitHub.

## 3. Ambiente de testes

- Sistema operacional: Windows
- Python 3.12
- Flask
- SQLite
- Visual Studio Code
- PowerShell
- Navegador web

Foi utilizada uma cópia independente do projeto, denominada serviceflow-teste, sem interferência no banco de dados original.

## 4. Dados utilizados

- Cliente: Carlos Teste
- Veículo: Chevrolet Onix
- Placa fictícia: TST1A23
- Serviço: Chave codificada
- Valor: R$ 250,00
- Ordem de serviço: 0001
- Previsão de entrega: 12/12/2026

## 5. Resultados dos testes

| ID | Teste | Resultado |
| --- | --- | --- |
| T01 | Clonagem do repositório | Aprovado |
| T02 | Verificação dos arquivos | Aprovado |
| T03 | Instalação das dependências | Aprovado |
| T04 | Criação do banco de dados | Aprovado após inicialização |
| T05 | Autenticação administrativa | Aprovado |
| T06 | Cadastro de clientes | Aprovado |
| T07 | Cadastro de veículos | Aprovado |
| T08 | Cadastro de serviços | Aprovado |
| T09 | Criação de ordem de serviço | Aprovado |
| T10 | Acompanhamento pelo cliente | Aprovado |
| T11 | Atualização de status | Aprovado |
| T12 | Controle de pagamentos | Aprovado |
| T13 | Relatório financeiro | Aprovado conforme confirmação do executor |
| T14 | Impressão em PDF | Aprovado |
| T15 | Histórico do cliente | Aprovado |
| T16 | Persistência dos dados | Aprovado |

## 6. Ocorrências identificadas

### 6.1. Inicialização do banco de dados

Durante a criação do administrador, foi identificado o seguinte erro:

sqlite3.OperationalError: no such table: usuarios

A ocorrência foi resolvida executando o arquivo banco.py antes de criar o administrador.

Após a inicialização, as tabelas foram verificadas e o procedimento foi concluído.

### 6.2. Divergência no valor previsto

O roteiro inicial previa um serviço de R$ 350,00. Entretanto, o valor efetivamente cadastrado foi de R$ 250,00.

O documento PDF apresentou corretamente o valor cadastrado. A diferença foi esclarecida pelo responsável pelo teste, não caracterizando uma falha de impressão.

## 7. Evidências

- Documento PDF da ordem de serviço 0001, disponível em evidencias/OS_001_Teste.pdf.
- Resultados registrados durante a execução manual dos testes.

As demais verificações foram realizadas manualmente, sem armazenamento de capturas de tela no repositório.

## 8. Limitações

Os testes foram realizados manualmente, em ambiente local e com dados fictícios.

Não foram realizados testes de carga, auditoria completa de segurança ou validação em ambiente de produção.

A validação formal com a empresa beneficiada permanece pendente.

## 9. Conclusão

As principais funcionalidades avaliadas apresentaram resultados satisfatórios no cenário testado.

O sistema pôde ser instalado a partir do repositório GitHub, permitindo a execução do fluxo de atendimento, desde o cadastro do cliente até a entrega do serviço e o registro do pagamento.

A próxima etapa consiste na validação com a empresa beneficiada e na documentação acadêmica dos resultados.

