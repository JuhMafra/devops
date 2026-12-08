# Aula 07 — Kubernetes: fundamentos e critérios de adoção

[Voltar à trilha](../README.md) · Slides em preparação pelo professor.

## Você já deve saber
Imagens, containers, Compose, rede, CI/CD e estado desejado.

## O que esta aula entrega
Entender a orquestração declarativa: Pod, Deployment, Service, reconciliação (self-healing), escalabilidade e limites operacionais. Identificar quando Kubernetes é desnecessário.

## Bloco teórico — roteiro proposto de 120 minutos

| Minutos | Tema | Condução |
|---|---|---|
| 00–10 | Retomada | Compose em um host; quais problemas aparecem com vários hosts? |
| 10–20 | Orquestração | Estado desejado versus observado; papel do cluster e seus controladores. |
| 20–35 | Pod | Unidade de execução; containers compartilham rede e podem compartilhar volumes. Pod não é VM; normalmente é descartável. |
| 35–50 | Deployment | Controla ReplicaSets que mantêm Pods, réplicas e atualizações graduais. Distinguir imagem de estado desejado. |
| 50–65 | Service | Endpoint estável para Pods selecionados por labels; Pod IP pode mudar; ClusterIP não implica acesso público. |
| 65–80 | Self-healing | Simular no quadro a perda de um Pod; o controlador cria substituto. Não significa corrigir bugs nem recuperar dados automaticamente. |
| 80–95 | Scaling | Réplicas horizontais; escala manual e HPA; HPA depende de métricas e configuração. Escala de Pods não equivale a escala dos nós. |
| 95–110 | Quando NÃO usar K8s | Site estático, aplicação pequena em único host, equipe sem capacidade operacional ou requisitos já satisfeitos por PaaS/Compose. Comparar custo, complexidade, manutenção e necessidade real. |
| 110–120 | Síntese | Cenário de falha e escolha arquitetural; verificar entendimento de Pod, Deployment e Service. |

## Registro versionado — M7
Crie `evidencias/M7.md` com suas próprias palavras: (1) explique o papel de Pod, Deployment e Service; (2) descreva o que acontece se um Pod for removido e como aumentar réplicas; (3) justifique por que o Painel de Status estático não exige Kubernetes e indique um cenário em que a adoção faria sentido. Abra um PR para revisão. Não é necessário escrever manifests ou implantar o projeto no Kubernetes.

## Prática complementar opcional
Se houver tempo e o professor homologar o ambiente, explore `kubernetes_fundamentos` ou `kubernetes_deployment` no Girus. Observe Pods e réplicas, acompanhe a substituição de um Pod gerenciado e a relação com o Service. Não utilize clusters externos. Não há pontuação adicional pelo laboratório opcional.

## Critério de pronto
O aluno diferencia os três objetos, explica reconciliação e escala e fundamenta a escolha de não adotar Kubernetes quando uma arquitetura mais simples atende aos requisitos.

## Referência oficial
https://kubernetes.io/docs/concepts/workloads/pods/ · https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ · https://kubernetes.io/docs/concepts/services-networking/service/ · https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/
