# Análise técnica de referência (revisão estática, não transcrição do Hermes)

## LAB-001 — SQL Injection

**Estado:** fraqueza confirmada por inspeção do código anterior; correção implementada no código posterior, sujeita à execução dos testes. **Ativo:** exemplo local SQLite em memória, sem rede. **Evidência:** função login em [exemplo anterior](../examples/vulnerable/app.py), que concatena os argumentos dentro do comando SQL; [app.py](../app.py) mantém SQL constante e parâmetros separados.

**Causa:** mistura de dados e sintaxe. Uma entrada que altera a gramática da consulta pode modificar o filtro de autenticação; dependendo do banco e privilégios, uma aplicação real pode sofrer acesso não autorizado, alteração ou indisponibilidade. Não foi executado bypass de autenticação.

**Classificação:** CWE-89; OWASP Injection; ATT&CK T1190 somente como hipótese contextual para uma aplicação publicamente exposta, não para este programa offline.

**CIA:** C alta potencial (acesso indevido), I e D condicionadas aos privilégios e operações existentes. Cenário hipotético de login público com dados críticos: impacto 3 × probabilidade 3 = 9 crítica, assumindo ausência de controles e entrada diretamente alcançável. No laboratório não há exposição nem dados reais; a classificação operacional não é transferível automaticamente. Risco real indeterminado sem contexto adicional.

**Correção:** usar parâmetros vinculados. Controles complementares para produção: hashing adequado de senhas, menor privilégio, limites de autenticação, TLS e monitoramento. A amostra usa texto puro fictício para isolar o conceito de parametrização, não é um sistema de autenticação completo.

**Aceite:** consulta constante com dois parâmetros, credencial fictícia correta aceita, incorreta rejeitada, apóstrofo legítimo tratado como dado, caracteres especiais não causam alteração da consulta, banco preservado. Evidência automatizada deve vir dos testes, não desta análise de referência. Revalidação pelo Hermes permanece separada.

## LAB-002 — Ubuntu exposto (cenário hipotético)

Não há host real nem varredura. Primeira lacuna: autorização. Depois: serviços expostos, versão/suporte, finalidade, dados, firewall, autenticação, logs e backups. Somente após contexto suficiente, avaliar inventário, redução de superfície, correções, acesso administrativo e monitoramento, com aprovação para comandos. Severidade indeterminada antes de obter evidências.
