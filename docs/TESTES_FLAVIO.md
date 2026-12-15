
# Relatório de Testes Funcionais e Avaliação de Usabilidade — ServiceFlow

## 1. Identificação

| Informação | Descrição |
|---|---|
| Instituição | Centro Universitário Mário Pontes Jucá (UMJ) |
| Curso | Análise e Desenvolvimento de Sistemas — EAD |
| Disciplina | Projeto Integrador |
| Professor | Márcio Lima |
| Projeto | ServiceFlow |
| Empresa atendida | Dinei Peças e Serviços |
| Responsável pelos testes | Flávio Lucas Tenório Nicolau |
| Integrante da equipe | Pedro Richard da Conceição Oliveira |
| Data dos testes | 15/12/2026 |
| Repositório | https://github.com/richardpedr/serviceflow |

## 2. Objetivo

Este relatório tem como objetivo documentar a execução dos testes funcionais, a avaliação de usabilidade e a identificação de oportunidades de melhoria no sistema ServiceFlow, desenvolvido para auxiliar no gerenciamento de serviços automotivos da empresa Dinei Peças e Serviços.

A atividade busca verificar o funcionamento das principais funcionalidades do sistema, considerando os processos administrativos, operacionais e financeiros, além da experiência de utilização pelo cliente.

## 3. Ambiente de testes

Os testes foram realizados em ambiente local de desenvolvimento, utilizando as seguintes tecnologias e ferramentas:

- Sistema operacional: Windows.
- Editor de código: Visual Studio Code.
- Linguagem de programação: Python 3.12.
- Framework web: Flask.
- Banco de dados: SQLite.
- Interface: HTML, CSS e JavaScript.
- Navegador: Microsoft Edge.
- Controle de versão: Git e GitHub.
- Ambiente virtual Python: .venv.
- Endereço utilizado nos testes: http://127.0.0.1:5001.
- Resolução simulada para dispositivos móveis: 390 x 844 pixels.

## 4. Metodologia

Foram realizados testes manuais de caixa-preta, com foco no comportamento das funcionalidades disponibilizadas pela interface do sistema.

Cada teste foi identificado por um código individual, contendo:

- Funcionalidade avaliada.
- Procedimento realizado.
- Resultado esperado.
- Resultado obtido.
- Situação final.
- Evidência correspondente.

Foram utilizados dados fictícios para evitar a exposição de informações pessoais de clientes reais.

A avaliação de usabilidade foi realizada individualmente pelo responsável pelos testes, utilizando uma escala de 1 a 5.

Os resultados representam o comportamento observado no ambiente local durante a execução dos cenários definidos, não constituindo uma certificação integral do sistema.

## 5. Dados utilizados nos testes

| Campo | Informação |
|---|---|
| Cliente | Rafael Almeida Teste |
| Veículo | Chevrolet Onix |
| Placa | ABC1D23 |
| Ano | 2020 |
| Cor | Prata |
| Serviço | Troca de óleo e filtro |
| Valor do serviço | R$ 250,00 |
| Ordem de serviço | Nº 0001 |
| Status após atualização | Em andamento |
| Situação financeira | Pago |

Os dados foram utilizados exclusivamente para fins acadêmicos e de validação funcional.

## 6. Testes funcionais

### TF01 — Login com credenciais válidas

- **Procedimento:** acessar a tela de autenticação e informar credenciais administrativas válidas.
- **Resultado esperado:** permitir o acesso ao painel administrativo.
- **Resultado obtido:** acesso realizado com sucesso após reiniciar a aplicação na porta 5001. Na tentativa inicial, ocorreu um erro HTTP 500 na porta 5000, cuja causa não foi determinada.
- **Situação final:** Aprovado no reteste.
- **Evidência:** [TF01 — Login com sucesso](evidencias/flavio/TF01_login_sucesso.png).

### TF02 — Login com credenciais inválidas

- **Procedimento:** informar credenciais inválidas na tela de autenticação.
- **Resultado esperado:** impedir o acesso ao sistema e informar a falha de autenticação.
- **Resultado obtido:** o acesso foi bloqueado e o sistema apresentou uma mensagem de erro.
- **Situação final:** Aprovado.
- **Evidência:** [TF02 — Login incorreto](evidencias/flavio/TF02_login_incorreto.png).

### TF03 — Cadastro de cliente

- **Procedimento:** acessar o módulo de clientes, preencher os dados fictícios e realizar o cadastro.
- **Resultado esperado:** armazenar os dados e disponibilizar o cliente na listagem.
- **Resultado obtido:** o cliente Rafael Almeida Teste foi cadastrado com sucesso.
- **Situação final:** Aprovado.
- **Evidência:** [TF03 — Cadastro de cliente](evidencias/flavio/TF03_cadastro_cliente.png).

### TF04 — Cadastro de veículo

- **Procedimento:** cadastrar um Chevrolet Onix, placa ABC1D23, vinculado ao cliente previamente cadastrado.
- **Resultado esperado:** armazenar o veículo e manter seu vínculo com o cliente.
- **Resultado obtido:** o veículo foi cadastrado e associado ao cliente.
- **Situação final:** Aprovado.
- **Evidência:** [TF04 — Cadastro de veículo](evidencias/flavio/TF04_cadastro_veiculo.png).

### TF05 — Cadastro de serviço

- **Procedimento:** cadastrar o serviço Troca de óleo e filtro, com valor de R$ 250,00.
- **Resultado esperado:** disponibilizar o serviço cadastrado para utilização nas ordens de serviço.
- **Resultado obtido:** o serviço foi cadastrado e disponibilizado no sistema.
- **Situação final:** Aprovado.
- **Evidência:** [TF05 — Cadastro de serviço](evidencias/flavio/TF05_cadastro_servico.png).

### TF06 — Criação de ordem de serviço

- **Procedimento:** criar uma ordem de serviço vinculando o cliente, o veículo e o serviço previamente cadastrados.
- **Resultado esperado:** gerar uma ordem de serviço com os dados associados e o valor correspondente.
- **Resultado obtido:** a ordem de serviço nº 0001 foi criada com valor total de R$ 250,00.
- **Situação final:** Aprovado.
- **Evidência:** [TF06 — Criação de ordem de serviço](evidencias/flavio/TF06_criacao_ordem_servico.png).

### TF07 — Alteração de status da ordem de serviço

- **Procedimento:** acessar a ordem de serviço cadastrada e alterar seu status para Em andamento.
- **Resultado esperado:** atualizar e armazenar o novo status da ordem de serviço.
- **Resultado obtido:** o status foi alterado para Em andamento.
- **Situação final:** Aprovado.
- **Evidência:** [TF07 — Alteração de status](evidencias/flavio/TF07_alteracao_status.png).

### TF08 — Acompanhamento pelo cliente

- **Procedimento:** acessar a funcionalidade pública de acompanhamento em uma janela de navegação anônima e consultar a ordem de serviço.
- **Resultado esperado:** permitir ao cliente acompanhar sua ordem de serviço sem acessar o painel administrativo.
- **Resultado obtido:** a consulta foi realizada com sucesso, permitindo o acompanhamento da ordem.
- **Situação final:** Aprovado.
- **Evidência:** [TF08 — Acompanhamento pelo cliente](evidencias/flavio/TF08_acompanhamento_cliente.png).

### TF09 — Registro de pagamento

- **Procedimento:** registrar o pagamento referente à ordem de serviço nº 0001.
- **Resultado esperado:** atualizar a situação financeira da ordem e contabilizar o valor recebido.
- **Resultado obtido:** a ordem passou a apresentar a situação Pago, com valor recebido de R$ 250,00.
- **Situação final:** Aprovado.
- **Evidência:** [TF09 — Registro de pagamento](evidencias/flavio/TF09_registro_pagamento.png).

### TF10 — Painel financeiro

- **Procedimento:** acessar o módulo financeiro, conferir os indicadores e utilizar o filtro mensal.
- **Resultado esperado:** apresentar os valores financeiros correspondentes aos registros existentes.
- **Resultado obtido:** o painel apresentou os seguintes valores:

| Indicador | Resultado |
|---|---:|
| Valor total | R$ 250,00 |
| Valor recebido | R$ 250,00 |
| Valor pendente | R$ 0,00 |
| Percentual recebido | 100% |
| Percentual pendente | 0% |
| Ordens de serviço | 1 |

O funcionamento do filtro mensal também foi verificado.

- **Situação final:** Aprovado.
- **Evidência:** [TF10 — Painel financeiro](evidencias/flavio/TF10_painel_financeiro.png).

### TF11 — Histórico do cliente

- **Procedimento:** acessar o histórico do cliente previamente cadastrado.
- **Resultado esperado:** apresentar os registros de serviços associados ao cliente.
- **Resultado obtido:** o histórico foi consultado com sucesso, permitindo a visualização dos registros vinculados.
- **Situação final:** Aprovado.
- **Evidência:** [TF11 — Histórico do cliente](evidencias/flavio/TF11_historico_cliente.png).

### TF12 — Impressão da ordem de serviço

- **Procedimento:** acessar a ordem de serviço nº 0001, utilizar a funcionalidade de impressão e salvar o documento em PDF.
- **Resultado esperado:** gerar um documento legível contendo as principais informações da ordem de serviço.
- **Resultado obtido:** o documento foi gerado em uma página, contendo os dados do cliente, veículo, serviço, valor, status operacional, situação financeira e campos de assinatura.
- **Observação:** foram identificados elementos adicionais de impressão do navegador, cuja remoção pode melhorar a apresentação do documento.
- **Situação final:** Aprovado.
- **Evidências:**
  - [TF12 — Tela de impressão](evidencias/flavio/TF12_impressao_ordem_servico.png).
  - [TF12 — Ordem de serviço em PDF](evidencias/flavio/TF12_ordem_servico.pdf).

### TF13 — Responsividade em dispositivos móveis

- **Procedimento:** utilizar as ferramentas de desenvolvedor do Microsoft Edge para simular uma tela de 390 x 844 pixels e verificar as telas de login, painel administrativo e ordens de serviço.
- **Resultado esperado:** permitir a utilização das funcionalidades em telas menores, mantendo a legibilidade e o acesso aos controles.
- **Resultado obtido:** as telas apresentaram adaptação à resolução simulada. A tela de login permaneceu legível, os indicadores do painel foram reorganizados e a tabela de ordens de serviço permitiu rolagem horizontal.
- **Observações:** o menu administrativo ocupa uma parcela significativa do espaço vertical, e a tabela de ordens de serviço exige rolagem horizontal.
- **Situação final:** Aprovado com ressalvas de usabilidade.
- **Evidências:**
  - [TF13 — Responsividade do login](evidencias/flavio/TF13_responsividade_login.png).
  - [TF13 — Responsividade do painel](evidencias/flavio/TF13_responsividade_painel.png).
  - [TF13 — Responsividade das ordens](evidencias/flavio/TF13_responsividade_ordens.png).

### TF14 — Persistência dos dados

- **Procedimento:** interromper a execução do servidor Flask, reiniciar a aplicação sem excluir ou reinicializar o banco de dados e acessar novamente o sistema.
- **Resultado esperado:** preservar os registros cadastrados antes da interrupção do servidor.
- **Resultado obtido:** os registros de cliente, veículo, serviço, ordem de serviço, status e pagamento permaneceram disponíveis após o reinício. Os valores financeiros também foram preservados.
- **Situação final:** Aprovado.
- **Evidências:**
  - [TF14 — Tela de acesso após reinício](evidencias/flavio/TF14_persistencia_painel.png).
  - [TF14 — Ordem de serviço preservada](evidencias/flavio/TF14_persistencia_ordem.png).
  - [Evidência complementar — Painel administrativo após reinício](evidencias/flavio/TF15_avaliacao_usabilidade.png).

### TF15 — Avaliação de usabilidade

- **Procedimento:** avaliar a experiência de utilização do sistema após a execução dos testes anteriores, considerando dez critérios de usabilidade.
- **Resultado esperado:** identificar a facilidade de utilização das funcionalidades e possíveis oportunidades de melhoria.
- **Resultado obtido:** a avaliação individual apresentou média de 4,8 pontos em uma escala de 1 a 5.
- **Situação final:** Aprovado.
- **Evidência complementar:** [TF15 — Interface administrativa](evidencias/flavio/TF15_avaliacao_usabilidade.png).

## 7. Resultado consolidado dos testes

| Código | Funcionalidade | Situação final |
|---|---|---|
| TF01 | Login correto | Aprovado no reteste |
| TF02 | Login incorreto | Aprovado |
| TF03 | Cadastro de cliente | Aprovado |
| TF04 | Cadastro de veículo | Aprovado |
| TF05 | Cadastro de serviço | Aprovado |
| TF06 | Criação de ordem de serviço | Aprovado |
| TF07 | Alteração de status | Aprovado |
| TF08 | Acompanhamento pelo cliente | Aprovado |
| TF09 | Registro de pagamento | Aprovado |
| TF10 | Painel financeiro | Aprovado |
| TF11 | Histórico do cliente | Aprovado |
| TF12 | Impressão de ordem de serviço | Aprovado |
| TF13 | Responsividade móvel | Aprovado com ressalvas |
| TF14 | Persistência dos dados | Aprovado |
| TF15 | Avaliação de usabilidade | Aprovado |

### 7.1 Indicadores

| Indicador | Resultado |
|---|---:|
| Testes planejados | 15 |
| Testes executados | 15 |
| Testes aprovados no resultado final | 15 |
| Testes reprovados no resultado final | 0 |
| Testes não executados | 0 |
| Percentual de execução | 100% |
| Percentual de aprovação final | 100% |
| Evidências registradas | 19 arquivos |

O percentual de aprovação considera os resultados finais dos cenários executados, incluindo o reteste do TF01 e as ressalvas registradas no TF13.

## 8. Avaliação de usabilidade

A avaliação foi realizada pelo responsável pelos testes, utilizando a seguinte escala:

- 1 — Muito ruim.
- 2 — Ruim.
- 3 — Regular.
- 4 — Bom.
- 5 — Excelente.

### 8.1 Resultados

| Critério | Nota |
|---|---:|
| Facilidade para realizar o login | 5/5 |
| Facilidade de navegação pelo menu | 5/5 |
| Clareza dos textos e botões | 5/5 |
| Facilidade para realizar cadastros | 5/5 |
| Facilidade para criar ordens de serviço | 5/5 |
| Organização do painel financeiro | 4/5 |
| Facilidade de acompanhamento pelo cliente | 5/5 |
| Qualidade visual da interface | 5/5 |
| Facilidade de utilização pelo celular | 4/5 |
| Experiência geral com o sistema | 5/5 |
| **Pontuação total** | **48/50** |
| **Média geral** | **4,8/5,0** |
| **Percentual da pontuação máxima** | **96%** |

### 8.2 Análise dos resultados

A avaliação apresentou resultados positivos quanto à facilidade de navegação, clareza das informações, realização de cadastros e utilização das principais funcionalidades.

O painel financeiro e a utilização em dispositivos móveis receberam nota 4, indicando uma percepção positiva, mas com margem para aprimoramento.

Na avaliação móvel, foram identificadas oportunidades de melhoria relacionadas à ocupação do espaço pelo menu administrativo e à necessidade de rolagem horizontal na tabela de ordens de serviço.

Não foram registradas observações adicionais específicas sobre a nota atribuída ao painel financeiro.

Ressalta-se que a avaliação representa a percepção individual do responsável pelos testes, não correspondendo a uma pesquisa de satisfação realizada com funcionários ou clientes da empresa.

## 9. Ocorrências identificadas

### OC01 — Erro HTTP 500 durante o acesso inicial

- **Descrição:** durante a tentativa inicial de acesso à aplicação na porta 5000, foi apresentado um erro interno do servidor.
- **Impacto:** impossibilidade temporária de acessar o sistema.
- **Ação realizada:** reinicialização da aplicação a partir do diretório correto do projeto, utilizando a porta 5001.
- **Resultado:** o acesso foi restabelecido e os testes prosseguiram normalmente.
- **Causa raiz:** não determinada.
- **Situação:** contornado no ambiente de testes, com investigação recomendada.

### OC02 — Ocupação do espaço pelo menu em dispositivos móveis

- **Descrição:** o menu administrativo ocupa uma parcela significativa da área vertical disponível em telas menores.
- **Impacto:** redução do espaço disponível para visualização do conteúdo.
- **Situação:** oportunidade de melhoria.

### OC03 — Rolagem horizontal na tabela de ordens de serviço

- **Descrição:** a visualização completa das colunas da tabela exige rolagem horizontal em dispositivos móveis.
- **Impacto:** necessidade de interações adicionais para consultar informações e acessar controles.
- **Situação:** oportunidade de melhoria.

### OC04 — Elementos adicionais na impressão

- **Descrição:** a impressão em PDF apresenta elementos automáticos do navegador, como cabeçalhos e endereço local.
- **Impacto:** redução da qualidade visual da apresentação do documento.
- **Situação:** oportunidade de melhoria.

## 10. Sugestões de melhorias

| Código | Sugestão | Benefício esperado | Prioridade sugerida |
|---|---|---|---|
| SM01 | Implementar menu retrátil em dispositivos móveis | Melhor aproveitamento do espaço da tela | Média |
| SM02 | Apresentar ordens de serviço em cartões na versão móvel | Reduzir a necessidade de rolagem horizontal | Média |
| SM03 | Aprimorar a apresentação da impressão em PDF e orientar a configuração dos cabeçalhos do navegador | Documentos mais limpos e profissionais | Baixa |
| SM04 | Investigar a ocorrência inicial do erro HTTP 500 | Identificar a causa e prevenir novas ocorrências | A investigar |

As sugestões possuem caráter técnico e não representam alterações já implementadas no código-fonte.

## 11. Organização das evidências

As evidências dos testes estão armazenadas no diretório:

`docs/evidencias/flavio/`

Foram registrados 19 arquivos, sendo 18 imagens no formato PNG e um documento no formato PDF.

Os arquivos foram identificados conforme os códigos dos testes, permitindo a rastreabilidade entre os procedimentos realizados e seus respectivos resultados.

A imagem do painel administrativo utilizada no TF15 também complementa a comprovação da persistência dos dados no TF14.

## 12. Contribuição individual

A contribuição de Flávio Lucas Tenório Nicolau neste projeto compreendeu:

- Configuração e execução do sistema em ambiente local.
- Realização de testes funcionais manuais.
- Validação dos fluxos de autenticação.
- Verificação dos cadastros de clientes, veículos e serviços.
- Validação da criação e atualização de ordens de serviço.
- Verificação da funcionalidade de acompanhamento pelo cliente.
- Validação dos registros de pagamento e indicadores financeiros.
- Consulta ao histórico de clientes.
- Verificação da geração de documentos em PDF.
- Avaliação da responsividade da interface.
- Verificação da persistência dos dados.
- Avaliação individual de usabilidade.
- Identificação de ocorrências e oportunidades de melhoria.
- Organização das evidências.
- Elaboração da documentação técnica dos testes.

A contribuição concentrou-se nas atividades de validação funcional, qualidade de software, avaliação de usabilidade e documentação técnica.

## 13. Limitações da avaliação

Os testes foram realizados manualmente, em ambiente local, com dados fictícios e um conjunto delimitado de cenários.

Não foram realizados testes específicos de carga, desempenho sob alta demanda, segurança aprofundada, concorrência ou recuperação de desastres.

A avaliação móvel foi realizada por meio de simulação no navegador, não abrangendo uma variedade de dispositivos físicos.

A aprovação dos cenários executados não garante a ausência de defeitos em outras condições de utilização.

## 14. Conclusão

A execução dos testes permitiu verificar o funcionamento das principais funcionalidades do ServiceFlow relacionadas ao gerenciamento de clientes, veículos, serviços, ordens de serviço e informações financeiras.

Os 15 cenários planejados foram executados e aprovados em seus resultados finais, considerando o reteste realizado após a ocorrência inicial de acesso e as ressalvas de usabilidade identificadas na interface móvel.

A avaliação individual de usabilidade alcançou média de 4,8 em uma escala de 1 a 5, correspondendo a 96% da pontuação máxima.

Foram identificadas oportunidades de aprimoramento relacionadas à responsividade, à apresentação dos documentos impressos e à investigação da ocorrência inicial do erro HTTP 500.

Diante dos resultados obtidos, considera-se que o ServiceFlow apresentou comportamento satisfatório nos cenários avaliados, demonstrando potencial para auxiliar na organização dos processos operacionais e administrativos da empresa Dinei Peças e Serviços.

---

**Responsável pelos testes e documentação:**

Flávio Lucas Tenório Nicolau

Análise e Desenvolvimento de Sistemas — UMJ

Projeto Integrador — ServiceFlow

15 de dezembro de 2026
