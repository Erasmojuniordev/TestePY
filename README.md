# Sistema de Cadastro e Login (JustPy)

## Objetivo do sistema
Este projeto implementa um sistema simples de cadastro e login de usuarios, com armazenamento em memoria. O foco e demonstrar organizacao por camadas e uso de POO em Python com JustPy.

## Estrutura de pastas
- `domain/`: regras e entidades do dominio (ex.: `Usuario`).
- `services/`: servicos de aplicacao (cadastro e autenticacao).
- `infra/`: infraestrutura de persistencia (repositorio em memoria).
- `ui/`: camada de interface (neste projeto, a UI esta em `app.py`).

## Como rodar
1. Instale as dependencias:
   - `pip install -r requirements.txt`
2. Execute a aplicacao:
   - `python app.py`

## Roteiro de demonstracao para o professor
1. Abrir a tela de cadastro e cadastrar um usuario valido.
2. Tentar cadastrar o mesmo email novamente (deve apresentar erro de duplicidade).
3. Fazer login com email e senha corretos (deve mostrar mensagem de boas-vindas).
4. Fazer login com senha incorreta (deve mostrar mensagem de erro).
