# Nameko Microservice Template v0.1

Desenvolvido para Python 3.9
Testado para uso com Python 3.11 (com requirements atualizado para versão)

Template v0 para microsserviços com python, com exemplos mínimos de como um microsserviço deve ser implementado e padrões simples de mantê-los em funcionamento

## Objetivos

- [X] Apresentar exemplos de serviços
- [X] Template de organização e explicação de uso do repositório

<a name="preq"/>

## Pré-requisitos

- Utiliza-se [Docker](https://docs.docker.com/engine/reference/commandline/cli/) para replicação de ambiente com docker-compose.
Necessário instalação para produzir os serviços

## Recursos

- [RabbitMQ](https://www.rabbitmq.com/) como message broker para operar a transmissão de mensagens entre serviços.
Instalado a partir de docker-compose para utilizar comunicação entre serviços com Remote Procedure Call (RPC)
Não é necessário para todos os serviços - apenas um message broker é necessário e apenas um existirá em um servidor, dado a necessidade de portas específicas ao protocolo de comunicação

### Pacotes

#### Principais

- [nameko](https://github.com/nameko/nameko): framework para microsserviços
- [gevent](https://www.gevent.org/): extensão de greenlet para nameko

#### Desenvolvimento

- [debugpy](https://github.com/microsoft/debugpy): implementação de DAP para python3 - uso com VSCode

Dependencias localizadas em [requirements.txt](requirements.txt) e [requirements.debug.txt](requirements.debug.txt)

## Instalação

1. Clone este repositório
2. Crie um ambiente virtual

Windows

            python -m venv /venv

Linux

            python3 -m venv ./venv

3. Ative o ambiente virtual

Windows

            ./venv/bin/Activate.ps1

Linux

            source ./venv/bin/activate

4. Instalar os pacotes

Windows

            pip install -r requirements.txt

Linux

            pip3 install -r requirements.txt

## Uso manual

### Debug - Testado em Linux e Windows (WSL) com VSCode

1. Execute comando ```docker compose -f docker-compose.debug.yml up``` e aguarde a subida dos containers
    - Use a flag ```-d``` para deixar de seguir a saída da montagem dos containers
2. Execute o comando de debug (F5)
3. Finalizando os testes, desmonte os containers com ```docker compose down```

#### Observações

- Containers são conectados diretamente à rede virtual host, permitindo-o que compartilhe conexôes de VPN ou túneis a fim de conectar a recursos externos ao docker

- **Não usar em produção**

### Produção

1. Execute comando ```docker compose up``` e aguarde a subida dos containers
2. Para remover os containers, desmonte-os com ```docker compose down```

- Atualizar imagens pode ser feito a partir do comando ```docker compose up --build```; situações que não permitir o download de imagens, subir a imagem construida

#### Observações

- Recursos [#Pré-requisitos](#preq) necessários

- Containers são isolados do host (não podem utilizar recursos entregues pelo host), mas é permitido a comunicação com recursos fora do docker, através de port forwarding
