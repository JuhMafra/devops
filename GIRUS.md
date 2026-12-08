# Ambiente de laboratório — Girus

Documentação: [portal](https://girus.io/), [projeto](https://github.com/linuxtips/girus), [CLI e catálogo](https://github.com/badtuxx/girus-cli), [índice consultado](https://raw.githubusercontent.com/badtuxx/girus-cli/main/index.yaml).

## Preparação no host
Docker funcional, Linux/macOS ou Windows com WSL2 e integração do Docker. O portal recomenda pelo menos 4 GB de RAM e 5 GB de disco; reserve espaço adicional para imagens. Use ambiente dedicado, não servidores de produção. Instale pela documentação oficial. Antes de executar instaladores remotos, confira o conteúdo e a origem.

```bash
curl -fsSL https://girus.linuxtips.io -o girus-install.sh
less girus-install.sh
# Execute apenas depois de conferir o arquivo:
bash girus-install.sh
girus create cluster
girus lab list
```

Se o catálogo oficial não estiver listado, confira a sintaxe da versão instalada (`girus repo add --help`) e, conforme documentação da CLI, use:

```bash
girus repo add girus-cli https://raw.githubusercontent.com/badtuxx/girus-cli/main/index.yaml
girus lab list
```

Instale pelo nome apresentado no catálogo (`girus lab install girus-cli NOME`, se necessário) e abra na interface web, seguindo a URL informada pelo Girus. O identificador do catálogo pode ter underscores e o nome interno do laboratório pode ter hífens; selecione o título correspondente, sem adivinhar.

## Laboratórios oficiais
| Aula | Identificador no índice |
|---|---|
| 02 | `linux_comandos-basicos`, `docker_fundamentos` |
| 03 | `docker_fundamentos-redes`, `docker_volumes`, `docker_compose` |
| 06 | `terraform_fundamentos` (somente demonstração até confirmar ambiente AWS isolado) |
| 07 (complementar opcional) | `kubernetes_fundamentos`, `kubernetes_deployment` |

A Aula 07 tem bloco teórico obrigatório e laboratório apenas complementar. Os IDs acima foram verificados no índice oficial em 08/12/2026; a execução real na versão instalada ainda precisa de smoke test. Para aulas 1, 4, 5, 6 e 8, há [laboratórios próprios](girus/README.md), preparados no formato ConfigMap do catálogo. CI/CD real depende do GitHub e de internet; os exercícios locais não substituem essa comprovação.

## Durante a aula
Use o terminal do laboratório. Antes de clonar, verifique `git --version`; antes de usar Docker, `docker info`; para Terraform, `terraform version`. Para Node, use `node --version` ou uma imagem Node aprovada pelo professor. Não confunda `localhost` do laboratório com o do host: prefira `curl` dentro do lab. O professor deve verificar a disponibilidade de acesso ao navegador, se necessário.

Para autenticar no GitHub, use um fluxo aprovado de autenticação com permissão mínima. Não cole tokens no URL do clone, não grave tokens no Git, não use `credential.helper store` em ambiente compartilhado e não inclua dados secretos nos logs. Revogue credenciais temporárias ao finalizar. Se o ambiente não oferecer autenticação segura, exporte os arquivos não sensíveis para o host e faça o push pelo cliente autenticado, sem executar o laboratório fora do Girus.

## Encerramento e solução de problemas
- Falha de cluster: `kind get clusters`, `kubectl get pods -n girus`, `kubectl get services -n girus` no host, se os CLIs estiverem instalados.
- Falha de Docker: confirme `docker info` no laboratório; reinicie apenas o lab afetado.
- Registry indisponível: professor deve pré-carregar as imagens nos ambientes corretos e confirmar que cada lab as acessa; não prometa execução offline antes disso.
- Antes de encerrar, faça push e verifique o commit no GitHub; não conte com a persistência do pod.
- Remova somente recursos que você criou. Não use `docker system prune -a` nem apague clusters de terceiros.
