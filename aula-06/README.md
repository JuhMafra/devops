# Aula 06 — Infraestrutura como código — Terraform

[Slides de referência](https://drive.google.com/open?id=1udPpNUx-rFdobWUUUtHpZcg7fIHMfPzb) · [Voltar à trilha](../README.md)

## Você já deve saber
Concluir ou registrar as pendências dos marcos anteriores.

## O que esta aula entrega
IaC, HCL, providers e resources, state, init/plan/apply/destroy, drift.

## Laboratório
iteam-terraform-local (principal); terraform_fundamentos (demonstração condicional). Consulte [GIRUS.md](../GIRUS.md) e [laboratórios próprios](../girus/README.md) quando aplicável.

## Atividade versionada
1. O lab oficial `terraform_fundamentos` usa `aws_instance` e provider AWS; não execute apply nesse lab sem sandbox comprovadamente isolado e autorização do professor. Use `iteam-terraform-local` para a prática gratuita.
2. Crie `infra/main.tf`, `variables.tf` e `outputs.tf` no seu projeto. Declare recurso integrado `terraform_data` com entrada parametrizada e um output útil. Use Terraform >= 1.4. Não adicione provider externo nem credenciais.
3. Execute `terraform fmt -check`, `init`, `validate`, `plan -out=local.tfplan`, revise e aplique o plano. Faça um segundo plan, que deve reportar nenhuma mudança. Altere uma variável e observe a diferença; restaure o valor original. Execute `destroy` e confirme ausência de recursos no state.
4. Versione somente HCL e lockfile se gerado. Registre saídas sanitizadas; não envie state, plano nem `.terraform/`.
5. Explique o que o recurso local simula e como seria diferente de provisionar uma VM AWS; diferencie Terraform e Ansible.

## Critério de pronto
HCL válido, plano revisado, apply, segundo plan sem mudanças e destroy comprovado, sem artefatos proibidos.

Registre o marco M6 em `evidencias/M6.md` no seu repositório, abra PR com o [modelo](../modelos/PR.md) e faça push antes de encerrar o Girus.

## Se você travou
Se a imagem do Girus tiver Terraform anterior a 1.4, professor deve homologar versão compatível antes da aula; não substitua por credenciais reais.

## Referência oficial
https://developer.hashicorp.com/terraform/language/resources/terraform-data
