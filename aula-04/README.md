# Aula 04 — Conteinerização e integração contínua

[Slides de referência](https://drive.google.com/open?id=1dHpxUWE_ph5FJh0M3LBzS1ZikvZhTfZv) · [Voltar à trilha](../README.md)

## Você já deve saber
Concluir ou registrar as pendências dos marcos anteriores.

## O que esta aula entrega
Dockerfile, multi-stage, GitHub Actions, teste automatizado no PR.

## Laboratório
iteam-ci-local + GitHub Actions. Consulte [GIRUS.md](../GIRUS.md) e [laboratórios próprios](../girus/README.md) quando aplicável.

## Atividade versionada
1. No Girus, execute `iteam-ci-local`. No seu projeto, use Node 22 (ou versão homologada pelo professor) para `npm ci`, `npm test`, `npm run build`. O exemplo dos slides usa Node 20; a atividade independente usa 22.
2. Escreva `Dockerfile` multi-stage: Node para build e Nginx para servir `dist/`. Escreva `.dockerignore`. Construa, rode em porta livre e valide HTTP e conteúdo.
3. Crie `.github/workflows/ci.yml`: gatilho `pull_request` para `main`, runner Linux, checkout, configuração Node, `npm ci`, `npm test`, `npm run build`. Não copie o workflow pronto do exemplo.
4. Em branch, altere propositalmente a função `availability` de modo que um teste falhe. Abra PR, capture o link do run vermelho; corrija sem remover teste, envie commit, capture run verde. Se o repositório permitir, exija o check na proteção da main; caso contrário, siga a regra manual de só mergear verde.

## Critério de pronto
Imagem com duas etapas, HTTP 200 e conteúdo; PR com dois runs reais (falha e sucesso); testes íntegros.

Registre o marco M4 em `evidencias/M4.md` no seu repositório, abra PR com o [modelo](../modelos/PR.md) e faça push antes de encerrar o Girus.

## Se você travou
Se CI não dispara, confira nome da branch, `on`, caminho do workflow e permissões. CI por si só não bloqueia merge sem proteção.

## Referência oficial
https://docs.github.com/en/actions
