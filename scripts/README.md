# Validação e publicação

No repositório do curso, execute `python3 scripts/validate_course.py` (Python 3 + PyYAML). Verifica trilha, links Markdown relativos, rubrica, manifests e ausência de soluções no starter. Não executa Docker, Terraform, Girus ou GitHub.

Em `starter/`, execute `npm ci && npm test && npm run build`. A atividade ainda não contém Dockerfile ou workflows porque são entregáveis do aluno.

## Publicar no GitHub
O arquivo ZIP inclui a árvore de trabalho; o arquivo `.bundle` separado preserva o histórico Git. Se usar o bundle, rode `git clone iteam-devops-modulo-11.bundle iteam-devops-modulo-11`, entre no diretório e altere o remote. Crie um repositório vazio (sem README) em sua conta. Com GitHub CLI autenticado e sem repositório remoto preexistente, `gh repo create virgiliojr94/iteam-devops-modulo-11 --private --source=. --remote=origin --push` para a árvore sem origin. Revise a visibilidade antes de tornar público; o material contém links aos slides institucionais. Se clonar o bundle, remova o origin local antes do comando (`git remote remove origin`). Alternativamente crie pelo navegador, configure `git remote add origin <URL do repositório criado>` e `git push -u origin main`. Não sobrescreva repositórios existentes.
