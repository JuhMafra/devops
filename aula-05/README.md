# Aula 05 — Cloud Computing e entrega contínua

[Slides de referência](https://drive.google.com/open?id=1wizSbRFYbZVIG_F4JKc0gN2aKT9r0Vts) · [Voltar à trilha](../README.md)

## Você já deve saber
Concluir ou registrar as pendências dos marcos anteriores.

## O que esta aula entrega
Nuvem, IaaS/PaaS/SaaS, modelos de implantação, CD e GitHub Pages.

## Laboratório
iteam-ci-local (build local) + GitHub Pages. Consulte [GIRUS.md](../GIRUS.md) e [laboratórios próprios](../girus/README.md) quando aplicável.

## Atividade versionada
1. No Girus, valide o build e confirme que `dist/` contém a aplicação e links relativos. Classifique Pages quanto à responsabilidade de infraestrutura e compare cloud pública, privada e híbrida.
2. Crie `.github/workflows/deploy.yml` com gatilho `push` na `main`, testes antes do build, permissões mínimas (`contents: read`, `pages: write`, `id-token: write` nos jobs necessários), upload do artefato `dist/` e job de deploy dependente do build. Use as actions oficiais do Pages e configure o ambiente `github-pages`.
3. No navegador, habilite Settings → Pages → Source: GitHub Actions. Abra PR com uma alteração textual identificável, confirme CI verde e faça merge. Verifique o run de deploy e abra a URL fornecida pelo GitHub.
4. No Girus, verifique a URL com `curl -fL` e confirme a alteração. Registre os links. Explique por que isso é implantação contínua automática e não publicação da imagem Docker.

## Critério de pronto
URL acessível, execução após merge, conteúdo correspondente e teste HTTP; documentação do fluxo separado do Docker.

Registre o marco M5 em `evidencias/M5.md` no seu repositório, abra PR com o [modelo](../modelos/PR.md) e faça push antes de encerrar o Girus.

## Se você travou
Pages requer rede e configuração/permissão do repositório. Se bloqueado por política, registre o impedimento; não declare deploy concluído.

## Referência oficial
https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
