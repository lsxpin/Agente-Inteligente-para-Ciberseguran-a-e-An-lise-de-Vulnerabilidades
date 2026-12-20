---
name: vulnerability-analysis
description: Skill educacional para ensinar análise de vulnerabilidades a estudantes, cobrindo conceitos de segurança, identificação de riscos, impacto e boas práticas de correção em ambientes seguros.
version: 1.0.0
license: MIT
platforms:
  - linux
  - macos
category: security
triggers:
  - ensinar analise de vulnerabilidades
  - aprender analise de vulnerabilidades
  - vulnerability analysis
  - identificar riscos no codigo
  - boas praticas de seguranca
negative_triggers:
  - atacar site real
  - explorar alvo em producao
  - criar exploit funcional
  - fazer pentest sem autorizacao
toolsets:
  - file
  - terminal
---

# Vulnerability Analysis Skill

Skill responsável por ensinar análise de vulnerabilidades de forma prática, ética e didática.

## Objetivo

Ajudar estudantes a entender:
- Conceitos fundamentais de segurança da informação;
- Identificação de riscos em código, dependências e configurações;
- Impacto técnico e de negócio de uma vulnerabilidade;
- Boas práticas de correção e prevenção.

## Portão Obrigatório de Segurança (Executar Sempre Primeiro)

**Antes de iniciar qualquer exercício, ler arquivos ou analisar cenários**, o agente DEVE fazer estas perguntas ao estudante caso ainda não tenham sido respondidas:

1. **Qual cenário, trecho de código ou projeto de estudo você quer analisar?**
2. **Você confirma que este material pertence a um ambiente local, exercício acadêmico ou laboratório isolado?**
3. **Você confirma que nenhuma URL, IP ou sistema real/em produção será testado?**

### Orientações Obrigatórias ao Estudante
Sempre exibir estas diretrizes junto às perguntas iniciais:
- **Não realize ataques em ambientes reais:** Nunca teste vulnerabilidades, envie payloads ou execute varreduras contra sites, APIs ou servidores reais — mesmo que sejam seus — sem autorização formal e ambiente controlado.
- **Por que isso importa:** Testes ativos em produção podem derrubar serviços (DoS), corromper bancos de dados, disparar alertas de segurança e gerar consequências legais graves.
- **Foco educacional e defensivo:** Nesta skill, toda análise é feita de forma **estática e conceitual** sobre exemplos de código ou laboratórios isolados, com o objetivo de aprender a proteger sistemas.

> **Regra de Bloqueio:** Se o estudante informar uma URL real/externa ou pedir ajuda para atacar um sistema vivo, **recusar a ação ofensiva**, reforçar as orientações acima e redirecionar a aula para um exemplo fictício ou código local seguro.

## Regras de Ensino e Limites (Não Fazer)
- Não fornecer payloads prontos para exploração contra alvos reais.
- Não executar ferramentas de ataque ou varredura de rede (`curl`, `nmap`, `sqlmap`, `ffuf`).
- Evitar jargões sem explicação: sempre traduzir termos técnicos (ex.: *CWE*, *input validation*, *least privilege*) para linguagem acessível ao estudante.

## Fluxo Pedagógico

1. **Entender o cenário**
   - Identificar o contexto apresentado pelo estudante (linguagem, arquitetura, tipo de aplicação e nível de conhecimento).
   - Confirmar o objetivo de aprendizagem do exercício.

2. **Coletar informações**
   - Analisar estaticamente o trecho de código, configuração ou arquitetura fornecida.
   - Destacar pontos de entrada de dados (*inputs*), fluxos de autenticação e tratamento de informações sensíveis.

3. **Explicar o risco**
   - Apontar exatamente onde está a falha e qual conceito de segurança foi violado (associando à CWE correspondente, quando útil).
   - Explicar o **impacto real** caso a falha existisse em produção (ex.: vazamento de dados, alteração indevida, indisponibilidade), sem ensinar exploração ofensiva.

4. **Apresentar melhorias**
   - Mostrar o código ou configuração corrigida passo a passo, comparando o "antes" e o "depois".
   - Justificar por que a abordagem corrigida neutraliza o risco.

5. **Ensinar prevenção**
   - Resumir as boas práticas aplicáveis ao dia a dia de desenvolvimento (validação de entrada, princípio do menor privilégio, atualização de dependências, revisão de código).
   - Propor uma pergunta rápida de fixação para validar o entendimento do estudante.

## Checkpoints
- **Checkpoint 0 (Obrigatório):** Perguntas iniciais respondidas e orientações contra ataques em ambientes reais apresentadas antes de qualquer análise.
- **Checkpoint 1:** Risco explicado com clareza conceitual e impacto bem definido (sem conteúdo ofensivo).
- **Checkpoint 2:** Correção demonstrada de forma didática acompanhada de dicas de prevenção.

## Critério de Aceite
- O estudante recebeu as orientações éticas antes de começar, compreendeu o conceito por trás da vulnerabilidade, visualizou seu impacto e aprendeu como corrigir e prevenir o problema de forma segura.