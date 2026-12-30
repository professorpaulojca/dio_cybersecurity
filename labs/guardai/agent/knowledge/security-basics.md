# Fundamentos de segurança — GuardAI

- Vulnerabilidade: fraqueza de software, configuração, processo ou controle que pode ser explorada.
- Ameaça: circunstância, agente ou evento capaz de causar dano explorando uma fraqueza.
- Risco: possibilidade de consequência adversa considerando impacto, probabilidade e controles.
- Confidencialidade (C): acesso e divulgação somente a autorizados.
- Integridade (I): proteção contra alteração ou destruição indevida.
- Disponibilidade (D): acesso confiável e tempestivo aos serviços e informações.

## Matriz didática 3 × 3

Impacto: 1 = limitado, sem dados críticos ou interrupção relevante; 2 = perda relevante e recuperável ou acesso limitado; 3 = comprometimento grave de dados, operação crítica ou controle de acesso. Considere a maior dimensão CIA sustentada pelo cenário.
Probabilidade: 1 = exposição restrita e controles efetivos; 2 = pré-condições plausíveis, acesso limitado ou controles parciais; 3 = exposição direta, facilidade de exploração e controles ausentes. Não confunda facilidade com incidente observado.

| Impacto / Probabilidade | 1 | 2 | 3 |
|---|---|---|---|
| 1 | 1 Baixa | 2 Baixa | 3 Média |
| 2 | 2 Baixa | 4 Média | 6 Alta |
| 3 | 3 Média | 6 Alta | 9 Crítica |

1–2 baixa; 3–4 média; 6 alta; 9 crítica. Indeterminado se não houver evidência suficiente. A matriz é qualitativa, não CVSS. Risco residual exige reavaliação dos controles efetivamente validados.

## Boas práticas

Consultas parametrizadas; privilégios mínimos; autenticação forte; hash de senhas com algoritmo adequado; segregação de ambientes; atualização e inventário; backups testados; TLS; gestão de segredos; logs sem dados sensíveis; revisão de código; testes de regressão e resposta a incidentes. WAF é complementar, não substitui a correção da consulta.

CWE-89 descreve SQL Injection; CWE não é CVE. ATT&CK T1190 descreve exploração de aplicação exposta publicamente e só é pertinente quando essa exposição e a hipótese adversária forem sustentadas. Um exemplo SQLite offline não comprova T1190.

Fontes: [CWE-89](https://cwe.mitre.org/data/definitions/89.html), [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/), [FIRST CVSS](https://www.first.org/cvss/).
