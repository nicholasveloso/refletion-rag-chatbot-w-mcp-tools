# Como usar o repositório após template

Para a preparação do ambiente para o novo projeto, considere o seguinte:

1. Toda apresentação de recurso externo deve vir com uma referência à página do recurso
2. As tarefas abaixo servem para indicar quais arquivos devem ser alterados para que adapte o repositório

## Tarefas

### README

Reescrever README:

- [ ] Título
- [ ] Resumo do repositorio
- [ ] Objetivos do projeto
- [ ] Adaptar Pré-requisitos (caso algum outro seja adicionado para o projeto)
- [ ] Adaptar Recursos (caso algum outro seja adicionado para o projeto)
- [ ] Apresentar principais pacotes (caso algum outro seja adicionado para o projeto)
- [ ] Adaptar processo de instalação (caso necessário)
- [ ] Adaptar processo de debug (caso necessário)
- [ ] Adaptar processo de produção (caso necessário)

### Geral

- [ ] Alterar nome de imagem nas tarefas de build: docker-compose, launch e task
- [ ] Alterar alterar porta de debug, alinhando quais já estão usadas
- [ ] Atualizar pacotes usados no projeto - requirements.txt

### Desenvolvimento

Seguir os passos abaixo para assegurar a entrega do serviço para servidor alvo

1. [ ] Serviço funciona localmente, em imagem docker (debug)
2. [ ] Serviço funciona localmente, em imagem docker (prod)
3. [ ] Serviço funciona em servidor de teste, em imagem docker (prod)
4. [ ] Serviço funciona em servidor alvo, em imagem docker (prod)