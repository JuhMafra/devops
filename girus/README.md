# Laboratórios próprios ITEAM para Girus

Quatro ConfigMaps originais, com cinco usos na trilha (o de CI local é reutilizado na Aula 05). O formato foi baseado no ConfigMap efetivamente presente no catálogo da CLI. São laboratórios de treino, não gabaritos da entrega. A instalação e a validação dentro do Girus estão pendentes de homologação do professor.

| Lab | Aula | Requisito específico |
|---|---|---|
| `iteam-git` | 01 | Git na imagem |
| `iteam-ci-local` | 04/05 | Node 22 local ou Docker e imagem node:22-alpine; starter disponível em `/tmp/iteam-ci` |
| `iteam-terraform-local` | 06 | Terraform >= 1.4 |
| `iteam-observabilidade` | 08 | Docker, curl e nginx:alpine |

## Instalar no cluster local do Girus (professor)
No host, após `girus create cluster`, confirme o contexto Kubernetes **do Girus**; nunca aplique em cluster de produção. A documentação e os labs originais utilizam ConfigMaps com label `app: girus-lab-template` no namespace `girus`. Verifique que esse namespace e o contexto são os do seu ambiente de laboratório.

```bash
kubectl config current-context
kubectl get namespace girus
# Só após confirmar o contexto:
kubectl apply -f girus/labs/ -R
kubectl get configmaps -n girus -l app=girus-lab-template
```

Abra a interface Girus e procure pelos títulos ITEAM. Se a versão instalada não carregar os novos ConfigMaps, confira o mecanismo de descoberta documentado para aquela versão; não altere o backend nem force instalação em outro cluster. Os manifests também podem ser distribuídos por um catálogo depois de homologados. Para remover apenas os labs próprios, use `kubectl delete -f girus/labs/ -R` no mesmo contexto confirmado, após encerrar as sessões.

## Preparar CI local
Dentro do terminal do lab, clone o curso já publicado, copie `starter/.` para `/tmp/iteam-ci/` e entre nesse diretório. O lab verifica o build, não substitui runs reais do GitHub. Se o repositório ainda não estiver publicado, disponibilize a pasta starter por mecanismo autorizado e testado de transferência; não presuma que o filesystem do host é o mesmo do pod.

A imagem de referência é `linuxtips/girus-devops:0.1`, usada pelo upstream. Os três labs que precisam de Docker ou Terraform usam a configuração privilegiada do upstream; execute somente no Girus pessoal/dedicado, nunca em Kubernetes compartilhado. O Git não precisa de privilégio. Verifique previamente versões, conteúdo e disponibilidade de imagens.

## Teste obrigatório
Siga [PROFESSOR.md](../PROFESSOR.md) e preencha [SMOKE-TEST.md](../modelos/SMOKE-TEST.md). As verificações locais de YAML não comprovam compatibilidade com o runtime. Labs podem perder estado ao encerrar; preserve evidências e commits.
