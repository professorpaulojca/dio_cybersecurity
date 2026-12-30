# GuardAI | Agente inteligente para AppSec e análise de vulnerabilidades

**DIO — AWS Cibersegurança** · Paulo José de Carlo Almeida · 30/12/2026

## Objetivo

Especializar o DIO Agent como mentor de segurança que esclarece contexto e autorização, analisa evidências, avalia CIA, impacto, probabilidade e severidade, orienta a correção e verifica o risco residual. O objetivo é ensinar o processo de decisão, não automatizar ataques. Nenhum modelo foi treinado: a especialização é declarativa, em Markdown.

Base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c), preservando as seis skills, a base de conhecimento e a documentação originais. Este laboratório fica em uma coleção pública de projetos DIO. O link de submissão é [o repositório raiz](https://github.com/professorpaulojca/dio_cybersecurity).

## Arquitetura

```mermaid
flowchart TD
    U[Estudante] --> H[Hermes / terminal VS Code]
    H --> A[AGENTS.md]
    A --> P[Persona GuardAI]
    A --> S[Skill vulnerability-analysis]
    S --> K[Base de conhecimento]
    S --> G{Contexto e autorização suficientes?}
    G -- Não --> Q[Perguntar contexto]
    Q --> U
    G -- Sim --> E[Analisar evidência e classificar risco]
    E --> R[Orientar correção e validação]
    R --> F[Ficha padronizada e risco residual]
```

## Arquivos criados e alterados

| Arquivo | Alteração |
|---|---|
| [AGENTS.md](AGENTS.md) | Registro da nova skill, conhecimento e gate defensivo |
| [agent/persona.md](agent/persona.md) | Especialização AppSec |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, CIA e boas práticas |
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Processo de análise e ficha uniforme |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Documentação humana |
| [examples/vulnerable/app.py](examples/vulnerable/app.py) | Login com SQL concatenado, apenas laboratório local |
| [app.py](app.py) | Login com parâmetros vinculados |
| [tests/test_guardai.py](tests/test_guardai.py) | Regressão SQL e contrato estrutural |
| [docs/hermes-lab.md](docs/hermes-lab.md) | Instalação, prompts e execução |
| [docs/analysis.md](docs/analysis.md) | Análise técnica de referência |
| [docs/acceptance.md](docs/acceptance.md) | Rastreabilidade e rubrica |
| [evidence/README.md](evidence/README.md) | Estado das evidências e coleta real |

## Como rodar

Instale Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs), configure o modelo e abra a pasta do projeto no VS Code. Execute no terminal integrado:

```bash
git clone https://github.com/professorpaulojca/dio_cybersecurity.git
cd dio_cybersecurity/labs/guardai
python3 -m unittest discover -s tests -v
python3 app.py
hermes
```

Python 3.10+; laboratório sem dependências de terceiros, sem serviço HTTP, rede ou banco persistente. Não abra o Hermes na raiz da coleção: esta pasta contém o AGENTS.md que define a especialização. Veja [roteiro completo](docs/hermes-lab.md).

## Melhoria escolhida

Relatórios comparáveis, com evidência, CWE/OWASP/ATT&CK contextualizados, impacto, probabilidade, severidade por matriz 3 × 3, correção e validação. O agente não atribui pontuação sem contexto e não confunde a matriz didática com CVSS.

## Demonstração antes/depois

| Aspecto | Antes | Depois |
|---|---|---|
| Consulta | Concatenação | SQL constante e parâmetros |
| Entrada com apóstrofo legítimo | Pode quebrar sintaxe | Tratada como dado |
| Risco | CWE-89 | Causa mitigada no caminho revisado, sujeita à validação |
| Escopo | SQLite fictício local | Mesmo escopo, sem exposição |

MITRE ATT&CK T1190 é pertinente à exploração de aplicações publicamente expostas; não se aplica automaticamente ao script offline. A vulnerabilidade é CWE-89. Veja [análise](docs/analysis.md) e [referências](agent/knowledge/security-basics.md).

## Evidências e limitações

A CI da coleção executa a suíte de regressão. Consulte os resultados reais em [Actions](https://github.com/professorpaulojca/dio_cybersecurity/actions). A revisão estática é documentada; a execução interativa do Hermes, as respostas reais e os prints permanecem pendentes. Não há afirmação de treinamento, exploração real ou varredura externa. O login é didático, com credenciais fictícias em texto puro, não adequado a produção.

A [matriz de aceite](docs/acceptance.md) distingue implementação, validação automática e sessões reais. Use exclusivamente ativos próprios ou formalmente autorizados.

## Documentação original do DIO Agent

### DIO Agent — guia original

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

### ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

### 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

### 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia riscos e orienta correções defensivas | "Como reviso este código de laboratório?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

### 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

### 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Para atualizar a coleção, use `git pull` na cópia local; incorporar mudanças do projeto base requer revisão para preservar a especialização GuardAI. Se baixou o .zip, baixe de novo.

---

### 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

### 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

### 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
