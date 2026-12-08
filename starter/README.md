# Painel de Status — atividade DevOps

Aplicação estática de status de serviços fictícios, sem dependências externas. O objetivo é construir a infraestrutura e o fluxo de entrega, não o frontend. Node 22 recomendado; Node >= 20 aceito para desenvolvimento local. A mesma versão deve ser usada no CI e na imagem.

## Começar no Girus
Clone o curso e copie o conteúdo de `starter/` (inclusive `.gitignore`) para uma pasta nova que não contenha `.git`. Exemplo, estando na raiz do curso:

```bash
mkdir ../devops-status
cp -a starter/. ../devops-status/
cd ../devops-status
git init -b main
npm ci
npm test
npm run build
npm run dev
```

Em outro terminal do mesmo lab, use `curl -f http://localhost:5173/`. Se Node não estiver instalado, use o ambiente Node homologado pelo professor no Girus; não instale dependências arbitrárias. Pare o servidor com Ctrl+C. Após criar o repositório vazio no GitHub, configure o remote, faça commit e push conforme Aula 01.

## Estrutura
`src/` contém HTML, CSS e JS; `test/` possui testes; `scripts/` contém build e servidor de desenvolvimento. O build gera `dist/` (não versione). O app usa caminhos relativos para funcionar em GitHub Pages de projeto. `availability()` calcula a porcentagem de serviços operacionais.

## O que falta construir
Dockerfile, Compose, script de ambiente, CI, CD, Terraform e runbook são sua atividade. Consulte a trilha no repositório do curso. Não remova os testes fornecidos.
