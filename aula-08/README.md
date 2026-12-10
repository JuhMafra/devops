# Aula 08 — Observabilidade, projeto e carreira

[Slides de referência](https://drive.google.com/open?id=1FfTN6fxuxbSr-XfIeNipJ9liHQk4XH3L) · [Voltar à trilha](../README.md)

## Você já deve saber
Concluir ou registrar as pendências dos marcos anteriores.

## O que esta aula entrega
Monitoramento versus observabilidade; logs, métricas, traces; projeto final.

## Laboratório
iteam-observabilidade. Consulte [GIRUS.md](../GIRUS.md) e [laboratórios próprios](../girus/README.md) quando aplicável.

## Atividade versionada
1. No Girus, execute `iteam-observabilidade` e observe logs HTTP, código de resposta e consumo do container. Diferencie contagem de requisições e uso de recursos de logs individuais.
2. Rode sua imagem em porta livre. Faça requisições de sucesso e a um caminho inexistente. Colete logs e uma amostra de `docker stats --no-stream`. Não invente métricas nem traces.
3. Pare apenas o container da atividade para simular indisponibilidade. Registre sintoma (falha de conexão), status, hipótese, ação de recuperação e novo HTTP 200. Remova o container no final.
4. Crie `RUNBOOK.md`: sintomas, comandos, interpretação, recuperação e critérios de escalonamento; descreva como traces ajudariam em uma aplicação distribuída e por que o frontend estático não os oferece.
5. Revise `ENTREGA.md` e apresente o repositório, CI/CD real, IaC local, URL e diagnóstico. Explique o fluxo sem depender de prints.

## Critério de pronto
Evidências de HTTP 200/404, logs, métricas, falha/recuperação e runbook; demonstração final.

Registre o marco M8 em `evidencias/M8.md` no seu repositório, abra PR com o [modelo](../modelos/PR.md) e faça push antes de encerrar o Girus.

## Se você travou
O Pages não expõe os logs do Nginx local: não atribua métricas desse container ao serviço publicado. Actions logs são logs de pipeline.

## Referência oficial
https://opentelemetry.io/docs/concepts/signals/
