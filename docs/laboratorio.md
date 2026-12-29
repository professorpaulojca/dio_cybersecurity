# Plano do laboratório autorizado

**Status:** proposto; não executado nesta entrega.

## Inventário e isolamento

| Componente | Finalidade | Evidência a coletar em execução futura |
|---|---|---|
| VirtualBox | Virtualização e isolamento | Configuração de rede e snapshots |
| Kali Linux | Estação de auditoria | Versão do SO e ferramentas |
| Medusa | Estudo de auditoria modular | Versão e módulos disponíveis |
| Metasploitable 2 | Alvo intencionalmente vulnerável | Inventário de serviços do próprio ambiente |
| DVWA | Exercício de autenticação Web | Configuração e estado do laboratório |

Obter imagens de fontes oficiais; manter o alvo vulnerável sem internet e sem bridge. Se precisar atualizar Kali, usar acesso temporário separado, removido antes da conexão com o alvo. Criar snapshots e não usar credenciais reais. A rede host-only permite comunicação com o host; uma rede interna do VirtualBox é mais restritiva. Confirmar isolamento antes de qualquer teste.

## Comandos de inventário (não executados)

```bash
cat /etc/os-release
python3 --version
medusa -h
```

## Matriz de exercícios

| ID | Cenário | Objetivo | Evidência esperada em futura prática |
|---|---|---|---|
| LAB-01 | FTP | Observar comportamento de autenticação repetida | Logs sanitizados e contagem de falhas |
| LAB-02 | DVWA | Comparar comportamento com e sem controles de login | Decisões e limites observados |
| LAB-03 | SMB | Reconhecer padrões distribuídos entre identidades | Eventos de autenticação por conta e origem |
| LAB-04 | Credenciais reutilizadas | Avaliar risco de reutilização | Resultado com dados exclusivamente fictícios |

Os exercícios de rede não fazem parte da evidência desta entrega. O simulador offline cobre os padrões de decisão com eventos predefinidos. Não contém wordlists de senhas, credenciais reais ou automação de tentativas contra serviços.

## Registro de uma futura execução

Registrar data, escopo autorizado, versões reais, estado de isolamento, caso de teste, resultado esperado/observado, evidência sanitizada, limitação e ação corretiva. Encerrar as VMs após o teste. Nunca publicar segredos ou endereços internos reais.
