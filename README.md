# Authentication Security Lab

**Brute Force · Detection · Mitigation | DIO — AWS Cibersegurança**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Scope](https://img.shields.io/badge/Escopo-Simula%C3%A7%C3%A3o%20offline-23654D) ![OWASP](https://img.shields.io/badge/OWASP-Top%2010%3A2025-333333)

**Autor:** Paulo José de Carlo Almeida · [GitHub](https://github.com/professorpaulojca)  
**Revisão:** 29/12/2026 · **Versão:** 1.0

## 1. Resumo executivo

Este projeto investiga falhas de autenticação e controles contra tentativas automatizadas de acesso. A proposta combina estudo de Kali Linux, Medusa, Metasploitable 2 e DVWA com uma simulação offline reproduzível em Python. O objetivo é comparar decisões de autenticação antes e depois da adoção de limites de tentativas e de uma exigência de segundo fator, além de relacionar o risco com controles AWS.

**Escopo e transparência:** a entrega adota a modalidade alternativa de documentação e exemplos de código prevista pela DIO. Os eventos são sintéticos; FTP, Web e SMB são rótulos de cenários, não conexões de rede. O Medusa, as VMs e os serviços AWS foram estudados, mas não executados nesta entrega. Nenhuma senha foi descoberta, nenhum acesso remoto foi obtido e nenhum print foi fabricado. O código não recebe alvos, credenciais ou endereços e não realiza conexões.

## 2. Fundamentação

| Técnica | Característica | Sinal de risco |
|---|---|---|
| Brute force / dictionary attack | Muitas tentativas de senha para uma conta; dicionários usam candidatos selecionados | Repetição de falhas por identidade |
| Password spraying | Uma ou poucas senhas tentadas contra várias contas | Falhas distribuídas entre identidades |
| Credential stuffing | Reutilização de pares de credenciais previamente comprometidos | Tentativas em várias contas e padrões anormais de origem |
| Enumeração de usuários | Identificação de contas existentes por diferenças nas respostas | Respostas inconsistentes ou consultas repetitivas |

Medusa é uma ferramenta modular de auditoria de autenticação em rede. A documentação Kali consultada apresenta a versão 2.3; a versão instalada deve sempre ser registrada no laboratório. DVWA e Metasploitable 2 são ambientes deliberadamente vulneráveis, inadequados para exposição pública.

## 3. Arquitetura de referência do laboratório

```mermaid
flowchart LR
    subgraph H[Host local - VirtualBox]
        subgraph N[Rede host-only sem rota externa]
            K[Kali Linux / Medusa]
            M[Metasploitable 2 / FTP e SMB]
            D[DVWA / Web]
            K --- M
            K --- D
        end
    end
    subgraph O[Simulação executada - offline]
        E[Eventos sintéticos] --> P[Política de autenticação]
        P --> L[Decisões / CSV]
        L --> T[Testes e análise]
    end
```

A topologia de VMs é proposta para um laboratório futuro autorizado, não uma evidência de implantação. A simulação executada é independente das VMs. Em VirtualBox, host-only inclui comunicação com o host; rede interna restringe a comunicação às VMs participantes. Não utilizar bridge, encaminhamento de portas ou acesso externo no alvo vulnerável. Consultar [plano de laboratório](docs/laboratorio.md).

## 4. Reprodução

Requisitos: Python 3.10+; nenhuma biblioteca de terceiros. A partir da raiz:

```bash
python3 -m unittest discover -s tests -v
python3 src/lab.py
```

No Windows, pode-se usar `py -3` em lugar de `python3`. Os testes validam decisões do modelo, não a segurança de um sistema real. A evidência CSV é gerada localmente em `evidence/simulation.csv`.

## 5. Resultados observados

Cada cenário possui cinco eventos de risco por modo e um controle positivo independente. O resultado de validade da credencial é um booleano predefinido, não uma tentativa de senha real. Na política protegida, três falhas por conta ou quatro por origem bloqueiam eventos subsequentes na janela sintética. Um evento válido não bloqueado exige MFA. Esses limiares são didáticos, não valores recomendados para produção.

| Decisão nos 20 eventos de risco por modo | Baseline | Protegido |
|---|---:|---:|
| Negado por credencial inválida | 16 | 14 |
| Limitado pela política | 0 | 6 |
| Aceito sem segundo fator | 4 | 0 |
| Total | 20 | 20 |

Nos quatro controles positivos de cada modo, o baseline aceita todos e o modo protegido exige MFA em todos. A simulação não modela a conclusão do segundo fator, expiração de janela, latência, atacantes distribuídos ou disponibilidade. A redução observada não representa eficácia medida em produção.

- [CSV de evidências](evidence/simulation.csv)
- [Saída da execução](evidence/run.txt)
- [Resultado dos testes](evidence/tests.txt)
- [Análise e controles](docs/mitigacao.md)
- [Mapeamento AWS](docs/aws.md)

## 6. Recomendações prioritárias

1. Eliminar credenciais padrão, adotar MFA resistente a phishing quando aplicável e bloquear senhas comprometidas.
2. Limitar tentativas por identidade e origem, com janelas e recuperação planejadas para evitar negação de serviço.
3. Usar respostas genéricas de autenticação e evitar exposição de serviços legados à internet.
4. Registrar eventos sem senhas, tokens ou dados pessoais desnecessários; criar alertas acionáveis e investigar anomalias.
5. Substituir FTP sem criptografia por alternativa segura conforme o caso; restringir SMB à rede autorizada; avaliar protocolos legados e privilégios mínimos.

## 7. Aplicação em AWS

```mermaid
flowchart LR
    U[Cliente] --> W[AWS WAF / proteção HTTP]
    W --> A[Aplicação / autenticação]
    A --> I[IdP / MFA]
    A --> C[CloudWatch Logs]
    G[GuardDuty / achados suportados] --> B[EventBridge]
    C --> S[Alarmes e resposta SOC]
    B --> S
```

WAF atua em tráfego web de recursos compatíveis, não em FTP/SMB. GuardDuty oferece detecções de ameaças específicas, como força bruta SSH em EC2; não substitui logs de autenticação nem garante detecção de todos os serviços. Ver [controles e limites](docs/aws.md).

## 8. Organização do repositório

```text
.
├── README.md
├── docs/                 # Referências, laboratório, mitigação e AWS
├── src/lab.py            # Simulador offline
├── tests/test_lab.py     # Testes unitários
├── evidence/             # Evidências sintéticas reproduzíveis
└── .github/workflows/    # CI com testes automatizados
```

## 9. Conclusão

A autenticação deve ser tratada como um conjunto de controles preventivos, detectivos e de resposta. A simulação evidencia que decisões de acesso podem mudar quando uma política de limitação e MFA é adicionada. Uma próxima etapa seria validar a política em ambiente real isolado, com autorização, métricas e evidências próprias.

## 10. Referências

Consulte [referências oficiais e contexto de atualização](docs/referencias.md). Material educacional: use exclusivamente ambientes próprios ou formalmente autorizados.


## Outros laboratórios da formação DIO

- [Malware Analysis & Defense Lab](labs/malware-defense/README.md): ransomware, keylogging, telemetria sintética, detecção e resposta defensiva.

- [GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades](labs/guardai/README.md): DIO Agent, Hermes, AppSec, SQL Injection, matriz de risco e testes de regressão.
