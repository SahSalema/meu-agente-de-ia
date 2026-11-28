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
- Controlar o número de tentativas de atendimento.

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

A função `ver_horarios_livres()` disponibiliza uma lista simulada de horários: 08h, 10h, 14h e 16h.

Quando o horário solicitado não está disponível ou não é identificado, o agente apresenta as alternativas existentes.

O agente permite até três tentativas. Após esse limite, encerra o atendimento com uma mensagem amigável.

## 5. Human in the Loop (HITL)

O projeto aplica o conceito de Human in the Loop, mantendo a decisão final sob controle humano.

Antes de registrar um agendamento, o sistema apresenta um resumo da solicitação e solicita confirmação:

- **S:** confirma e registra o agendamento.
- **N:** cancela sem gerar um novo registro.
- **Entrada inválida:** encerra sem registrar.

A confirmação do responsável pelo atendimento é simulada por uma pessoa utilizando o terminal.

O agente também possui tratamento de falhas na comunicação com o modelo de linguagem e na gravação do arquivo de agendamentos.

## 6. Estrutura do projeto

| Arquivo ou pasta | Descrição |
|---|---|
| `agente.py` | Código principal do agente |
| `requirements.txt` | Dependências do projeto |
| `fluxograma.png` | Representação visual do funcionamento |
| `LEIA-ME_Auto_Facil_corrigido.pdf` | Documentação acadêmica |
| `README.md` | Apresentação e documentação do repositório |
| `evidencias/` | Fotografias e registros textuais dos testes |
| `agendamentos.txt` | Arquivo gerado localmente durante a execução, após confirmação positiva |

## 7. Instalação e execução

### Pré-requisitos

- Python 3 instalado.
- Ollama instalado e em funcionamento.
- Terminal de comandos.
- Conexão com a internet para a instalação inicial das dependências e do modelo.

### Etapa 1 — Baixar o modelo

```bash
ollama pull qwen2.5:1.5b
```

### Etapa 2 — Instalar as dependências

No terminal, dentro da pasta do projeto, execute:

```bash
py -m pip install -r requirements.txt
```

### Etapa 3 — Executar o agente

```bash
py agente.py
```

Os comandos foram utilizados em ambiente Windows.

Após a instalação das dependências e do modelo, o agente pode funcionar localmente, mantendo o Ollama em execução.

## 8. Testes e validação

Foram executados três cenários principais para verificar o comportamento do agente.

| Teste | Cenário | Resultado |
|---|---|---|
| 01 | Solicitação às 14h com confirmação S | Agendamento registrado com sucesso |
| 02 | Solicitações às 12h, 15h e 17h | Alternativas apresentadas e encerramento após três tentativas |
| 03 | Solicitação às 16h com cancelamento N | Nenhum novo registro |

Os resultados demonstraram o funcionamento das regras de validação, do limite de tentativas e da confirmação humana nos cenários testados.

### Evidências dos testes

Os três cenários foram documentados por meio de fotografias das execuções reais do agente e registros textuais complementares.

| Teste | Evidência fotográfica | Registro textual |
|---|---|---|
| 01 — Agendamento confirmado | [Visualizar fotografia](evidencias/teste_01_agendamento_confirmado.jpeg) | [Consultar registros](evidencias/teste_01_registros_confirmados.txt) |
| 02 — Horário indisponível | [Visualizar fotografia](evidencias/teste_02_horario_indisponivel.jpeg) | [Consultar resultado](evidencias/teste_02_horario_indisponivel.txt) |
| 03 — Agendamento cancelado | [Visualizar fotografia](evidencias/teste_03_agendamento_cancelado.jpeg) | [Consultar resultado](evidencias/teste_03_cancelamento_validado.txt) |

As fotografias foram utilizadas em substituição às capturas de tela devido a dificuldades técnicas do equipamento e editadas exclusivamente para preservar informações pessoais, mantendo os resultados dos testes.

Os registros textuais dos testes 02 e 03 reproduzem as execuções reais do agente e complementam as evidências fotográficas.

[Consultar todas as evidências do projeto](evidencias/)

## 9. Limitações

1. **Disponibilidade simulada:** o agente não possui integração com uma agenda real nem bloqueio automático de horários reservados.

2. **Interpretação da linguagem natural:** o modelo pode apresentar interpretações inadequadas diante de mensagens ambíguas ou com múltiplos horários.

3. **Armazenamento local:** os agendamentos são registrados em arquivo TXT, sem integração com banco de dados.

## 10. Possibilidades de evolução

- Integração com sistemas reais de agendamento.
- Desenvolvimento de uma interface web ou mobile.
- Integração com WhatsApp.
- Implementação de banco de dados.
- Controle de datas e prevenção de agendamentos duplicados.
- Monitoramento dos atendimentos.
- Aprimoramento da interpretação de linguagem natural.

Essas funcionalidades representam possibilidades futuras e não fazem parte da versão atual do protótipo.

## 11. Documentação acadêmica e apresentação

### Documentação do projeto

O documento acadêmico apresenta o objetivo do agente, as instruções de instalação e execução, o fluxograma de funcionamento, os testes realizados e as três principais limitações.

[Consultar documentação do projeto em PDF](LEIA-ME_Auto_Facil_corrigido.pdf)

### Vídeo de apresentação

A apresentação audiovisual demonstra a proposta do Auto Fácil, sua arquitetura, as tecnologias utilizadas, os cenários de teste, as limitações e as possibilidades de evolução.

[Assista ao vídeo de apresentação do Auto Fácil no YouTube](https://youtu.be/-B5Gle68q2A)

## 12. Conclusão

O Auto Fácil demonstra como modelos de linguagem, ferramentas computacionais, regras de validação e supervisão humana podem atuar de forma integrada na automação de processos.

O projeto representa uma aplicação prática dos conhecimentos adquiridos durante a formação em Agentes de Inteligência Artificial, conectando tecnologia, atendimento ao cliente e melhoria de processos de negócio.

A solução demonstra o potencial da inteligência artificial na otimização de atividades operacionais, preservando a participação humana nas decisões de atendimento.

---

## Autoria

**Samira Salema**

Estrategista de Marketing com experiência em Marketing Digital e estudante de Ciência de Dados e Inteligência Artificial.

**Formação:** SCTEC — Aperfeiçoamento em Agentes de IA

**Ano:** 2026

**Projeto acadêmico | Inteligência Artificial | Automação de Processos**
