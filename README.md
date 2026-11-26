# Auto Fácil — Agente de Inteligência Artificial

**Projeto Final | SCTEC — Aperfeiçoamento em Agentes de IA | 2026**

## 1. Sobre o projeto

O Auto Fácil é um protótipo de agente de inteligência artificial desenvolvido para automatizar o atendimento inicial e auxiliar no agendamento de serviços de uma oficina mecânica.

A solução integra um modelo de linguagem executado localmente, ferramentas computacionais, regras de validação e supervisão humana, demonstrando a aplicação prática da inteligência artificial na automação de processos de atendimento.

## 2. Problema e objetivo

O atendimento manual para agendamento de serviços pode gerar demora, retrabalho e falhas de comunicação.

O objetivo do projeto é desenvolver um agente capaz de:

- Interpretar solicitações em linguagem natural.
- Identificar o horário solicitado pelo cliente.
- Consultar a disponibilidade de horários.
- Apresentar alternativas quando necessário.
- Solicitar confirmação humana antes do registro.
- Armazenar os agendamentos confirmados.

## 3. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python 3.14.3 | Desenvolvimento do agente |
| Visual Studio Code | Ambiente de desenvolvimento |
| Ollama | Execução local do modelo de linguagem |
| Qwen 2.5 — 1.5B | Interpretação de linguagem natural |
| Biblioteca Ollama 0.6.3 | Integração entre Python e o modelo |
| Arquivo TXT | Armazenamento local dos agendamentos |
| GitHub | Documentação e versionamento |

A solução utiliza um modelo de linguagem local, sem necessidade de contratação de uma API paga.

## 4. Arquitetura e fluxo de funcionamento

![Fluxograma do agente Auto Fácil](fluxograma.png)

O funcionamento do agente é organizado nas seguintes etapas:

1. Recebimento da solicitação do cliente.
2. Interpretação da mensagem pelo modelo de linguagem.
3. Identificação do horário solicitado.
4. Consulta à ferramenta Python de disponibilidade.
5. Validação do horário.
6. Apresentação do resumo do agendamento.
7. Confirmação humana.
8. Registro ou encerramento do atendimento.

O agente permite até três tentativas de identificação de um horário disponível.

## 5. Human in the Loop (HITL)

O projeto aplica o conceito de Human in the Loop, mantendo a decisão final sob controle humano.

Antes de registrar um agendamento, o sistema apresenta um resumo da solicitação e solicita confirmação:

- S: confirma e registra o agendamento.
- N: cancela sem gerar um novo registro.
- Entrada inválida: encerra sem registrar.

A confirmação é simulada por uma pessoa utilizando o terminal.

## 6. Estrutura do projeto

| Arquivo | Descrição |
|---|---|
| agente.py | Código principal do agente |
| requirements.txt | Dependências do projeto |
| fluxograma.png | Representação visual do funcionamento |
| LEIA-ME_Auto_Facil_corrigido.pdf | Documentação acadêmica |
| README.md | Apresentação e documentação do repositório |
| agendamentos.txt | Arquivo gerado durante a execução, após confirmação |

## 7. Instalação e execução

### Pré-requisitos

- Python instalado.
- Ollama instalado e em funcionamento.
- Terminal de comandos.

### Etapa 1 — Baixar o modelo

```bash
ollama pull qwen2.5:1.5b
```

### Etapa 2 — Instalar as dependências

No terminal, dentro da pasta do projeto:

```bash
py -m pip install -r requirements.txt
```

### Etapa 3 — Executar o agente

```bash
py agente.py
```

Os comandos foram utilizados em ambiente Windows.

## 8. Testes e validação

Foram executados três cenários principais para verificar o comportamento do agente.

| Teste | Cenário | Resultado |
|---|---|---|
| 01 | Solicitação às 14h com confirmação | Agendamento registrado |
| 02 | Solicitações às 12h, 15h e 17h | Alternativas apresentadas e encerramento após três tentativas |
| 03 | Solicitação às 16h com cancelamento | Nenhum novo registro |

Os resultados demonstraram o funcionamento das regras de validação, do limite de tentativas e da confirmação humana nos cenários testados.

## 9. Limitações

- Disponibilidade simulada, sem integração com uma agenda real ou bloqueio automático de horários reservados.
- Possibilidade de interpretações inadequadas diante de mensagens ambíguas ou com múltiplos horários.
- Armazenamento local em arquivo TXT, sem integração com banco de dados.

## 10. Possibilidades de evolução

- Integração com sistemas reais de agendamento.
- Desenvolvimento de uma interface web ou mobile.
- Integração com WhatsApp.
- Implementação de banco de dados.
- Controle de datas e prevenção de agendamentos duplicados.
- Monitoramento dos atendimentos.

Essas funcionalidades representam possibilidades futuras e não fazem parte da versão atual do protótipo.

## 11. Documentação acadêmica

[Consultar documentação do projeto em PDF](LEIA-ME_Auto_Facil_corrigido.pdf)

Assista ao vídeo no Youtube: https://youtu.be/0PCzfgnQ9Fo

## 12. Conclusão

O Auto Fácil demonstra como modelos de linguagem, ferramentas computacionais e supervisão humana podem atuar de forma integrada na automação de processos.

O projeto representa uma aplicação prática dos conhecimentos adquiridos durante a formação em Agentes de Inteligência Artificial, conectando tecnologia, atendimento ao cliente e melhoria de processos de negócio.

---

## Autoria

**Samira Salema**

Estrategista de Marketing com experiência em Marketing Digital e estudante de Ciência de Dados e Inteligência Artificial.

**Formação:** SCTEC — Aperfeiçoamento em Agentes de IA

**Ano:** 2026

**Projeto acadêmico | Inteligência Artificial | Automação de Processos**
