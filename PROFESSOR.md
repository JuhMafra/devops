# Guia do professor

## Pré-aula — obrigatório
1. Confirme carga horária, datas, dupla/individual e roteiro da Aula 07. Integre os slides quando estiverem prontos. Revise a rubrica antes de entregar aos alunos.
2. Em máquina representativa, instale Girus, anote versão do CLI e teste os labs oficiais indicados e os quatro labs próprios. Confirme Git, Docker/Compose, Terraform >= 1.4, `curl` e Node 22 (ou container de Node) disponíveis. Pré-carregue imagens conforme necessário. Verifique que o terminal do laboratório permite exportar arquivos e usar GitHub com credenciais seguras; se não, teste o fluxo de exportação para o host. Não solicite credenciais cloud.
3. Teste o catálogo: aplique os ConfigMaps conforme [girus/README.md](girus/README.md), inicie cada lab, execute todos os passos, confira validação positiva e negativa. Registre resultados em cópia de [SMOKE-TEST.md](modelos/SMOKE-TEST.md). Não publique como homologado até executar.
4. Crie um repositório descartável de teste e percorra a entrega: PR vermelho/verde, Pages acessível, Terraform local, Compose e diagnóstico. Verifique quotas e política institucional de visibilidade. Não faça demonstração em conta ou infraestrutura de produção.

## Condução sugerida
Aulas 1–6: 60 min teoria, 150 min laboratório/atividade, 30 min revisão. Aula 7: 120 min de teoria (roteiro minuto a minuto na aula). Aula 8: 60 min teoria, 120 min prática/demonstração, 60 min avaliação e revisão. Total 30h (9h teoria e 21h prática/revisão); ajuste conforme ritmo e calendário. Se um lab travar, use outro ambiente Girus previamente homologado ou registre impedimento e faça demonstração guiada. Sem internet, GitHub real não pode ser substituído por uma simulação avaliada como deploy.

## Avaliação
Confira o diff, histórico e runs pelo GitHub; peça reprodução de pelo menos um marco e valide o entendimento. A nota é por subcritério da rubrica, não por quantidade de commits. Não exija publicação de dados pessoais. Para material público, não copie PPTX ou conteúdo institucional sem permissão.

## Manutenção
Mudança na trilha, rubrica ou labs: abra issue/PR no repositório do curso; registre no CHANGELOG. Reexecute a validação estática e os smoke tests afetados. Não altere a atividade dos alunos no meio de uma entrega sem comunicação explícita.
