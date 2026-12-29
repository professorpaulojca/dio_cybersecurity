# Aplicação dos controles na AWS

Arquitetura conceitual; nenhum recurso foi provisionado ou cobrado.

| Controle | Aplicação | Limite |
|---|---|---|
| AWS WAF | Regras baseadas em taxa para endpoints HTTP de login em recursos compatíveis | Não protege diretamente protocolos FTP/SMB; limites por IP não substituem identidade |
| Amazon Cognito / IdP | MFA e políticas de autenticação de usuários, conforme configuração e compatibilidade | Não é proteção automática para todos os sistemas legados |
| Security Groups | Restringir tráfego de rede por origem e porta | Não interpreta senhas nem bloqueia por conta |
| Amazon GuardDuty | Achados de ameaças suportados, incluindo SSH brute force em EC2 | Não é um detector universal de falhas de login de aplicações |
| CloudWatch Logs e alarmes | Ingestão de eventos da aplicação e métricas de falhas | Depende de instrumentação, retenção e configuração corretas |
| EventBridge | Encaminhamento de achados compatíveis para resposta | Requer regras e destinos configurados |

## Critérios para produção

Definir limites com base no tráfego legítimo e nos requisitos do negócio, testar em modo de observação quando disponível, avaliar usuários atrás de NAT, fontes distribuídas, custos de logs e privacidade. Criar runbook e responsáveis por triagem. Não disponibilizar Metasploitable ou DVWA em instância pública.
