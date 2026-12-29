# Matriz de riscos e mitigação

Classificação qualitativa ilustrativa; não é um diagnóstico de sistema real.

| Risco | Prioridade inicial | Controle | Validação proposta |
|---|---|---|---|
| Senhas fracas ou padrão | Alta | Bloqueio de senhas comprometidas, senhas únicas, MFA | Teste da política e inventário de contas |
| Tentativas automatizadas | Alta | Rate limiting por conta e origem, backoff e alertas | Testes de limiar, janelas e recuperação |
| Enumeração | Alta | Respostas genéricas e comportamento consistente | Comparação de respostas e tempos |
| Exposição FTP/SMB | Alta | Segmentação, restrição de acesso, protocolos seguros | Revisão de regras e inventário |
| Falha de observabilidade | Alta | Logs estruturados, correlação e alertas | Exercício de detecção e resposta |
| Bloqueio abusivo de contas | Média | Recuperação segura e controles adaptativos | Teste de disponibilidade e falso positivo |

## Diretrizes atuais

A NIST SP 800-63B-4 estabelece mínimo de 15 caracteres para senha usada como fator único e admite mínimo de oito quando usada somente como parte de MFA; recomenda permitir pelo menos 64 caracteres, bloqueio de senhas comuns ou comprometidas e limitação de tentativas. Não exige composição arbitrária de caracteres nem rotação periódica sem evidência de comprometimento. Esses requisitos pertencem ao contexto da norma; avaliar sua aplicabilidade à organização.

OWASP Top 10:2025 A07 trata falhas de autenticação. A09 destaca registro e alertas de segurança. Adotar MFA resistente a phishing quando viável e armazenar senhas usando algoritmos próprios para derivação de senha com salt, conforme orientação técnica aplicável.

## Resposta a incidente

Detectar padrões de falha, validar contexto e impacto, restringir acesso suspeito, revogar sessões ou redefinir credenciais comprometidas quando necessário, preservar evidências, recuperar o serviço e ajustar a política. Não registrar senhas ou tokens. Medir falsos positivos e impacto em usuários legítimos.
