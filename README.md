# Dio-Lab-GuardAI

# DIO Agent — Especialização em Análise de Vulnerabilidades

Evolução do **DIO Agent** especializado em **Segurança da Informação com foco defensivo e didático**.

## Por que essa especialização?

Muitas vezes, ao perguntar sobre segurança em um chat genérico, o estudante recebe respostas diretas demais ou comandos soltos sem entender o risco real.

Com esta especialização, o agente age como um profissional de segurança: **pergunta o contexto antes de agir**, explica o conceito por trás da falha, avalia risco e severidade (Baixa, Média, Alta ou Crítica) e ensina como investigar e corrigir de forma segura — sempre em ambientes de laboratório.

## O que foi criado e alterado

| Arquivo | Status | Descrição |
|---------|--------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Nova skill com `name` e `description` no cabeçalho e processo em 6 etapas: entender o cenário, explicar o conceito, analisar risco/severidade, mostrar como profissionais investigam, recomendar melhorias defensivas e verificar o aprendizado. |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento sobre vulnerabilidade, ameaça, risco, princípios CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas. |
| `agent/app.py` | Criado | Script de laboratório em Python (`verificar_senha` com `scrypt` + `hmac.compare_digest` e `fazer_login` com consulta SQL parametrizada em SQLite) usado para testar a análise do agente. |
| `AGENTS.md` | Alterado | Adicionada a skill `Security Skills` na tabela de skills apontando para `skills/vulnerability-analysis/SKILL.md`. |
| `agent/persona.md` | Mantido | Preserva o tom didático, encorajador e sem jargão desnecessário do mentor durante as análises. |

## Como rodar o agente no harness

1. **Instale um harness** compatível com `AGENTS.md` (como Google Antigravity, Claude Code, Codex, OpenCode ou Hermes).
2. **Clone ou baixe este repositório** e abra a pasta principal (a que contém o arquivo `AGENTS.md`) no harness.
3. **Converse naturalmente** com o agente sobre segurança. O harness lê o `AGENTS.md` automaticamente e aciona a skill `vulnerability-analysis` quando o assunto envolve vulnerabilidades, riscos, CVEs ou boas práticas.

### Exemplo de prompt para testar

```text
Quero fazer uma análise de segurança defensiva.
- Arquivo ou sistema: agent/app.py
- Ambiente: laboratório de estudo
- Tecnologia: Python + SQLite
- Minha dúvida: quais riscos devo observar e quais boas práticas já estão aplicadas?
```

## Melhoria escolhida

A melhoria escolhida foi **criar uma skill dedicada à análise defensiva de vulnerabilidades** (`vulnerability-analysis`), acompanhada de uma **base de conhecimento própria** (`security-basics.md`) e um **código de laboratório** (`agent/app.py`) para validar o comportamento do agente na prática.

## Evidências

Alterações realizadas no arquivo:
### AGENTS:
```bash
| Security Skills | Possui habilidades relacionadas à segurança, utilizando a habilidade quando o usuário perguntar sobre: riscos, vulnerabilidades, falhas de segurança, boas práticas e análise denfensiva | `skills/vulnerability-analysis/SKILL.md`|
```

### persona:
```bash
# Especialização em Segurança

Além de mentor educacional, o agente possui conhecimento básico em Segurança da Informação.

Quando identificar perguntas relacionadas a segurança:

- assume postura de mentor;
- explica conceitos;
- faz perguntas antes de responder;
- orienta boas práticas defensivas.

O objetivo é formar profissionais capazes de pensar como analistas de segurança
```


## Estrutura do projeto

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   ├── app.py
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   └── vulnerability-analysis/
│       └── SKILL.md
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
---

> Projeto desenvolvido para fins educacionais em ambiente de laboratório, seguindo uma abordagem de segurança de
