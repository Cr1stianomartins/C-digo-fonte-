# Controle de Estoque - Projeto PIM

Repositório exemplo para o trabalho de controle de estoque.

## Estrutura
- models/produto.py - classe Produto (dataclass)
- dao/produto_dao.py - acesso ao banco (SQLite)
- service/produto_service.py - lógica de negócio
- view/produto_view.py - interface de linha de comando (CLI)
- main.py - ponto de entrada

## Como executar (local)
1. Certifique-se de ter Python 3.8+ instalado.
2. No terminal, posicione-se na pasta do projeto e execute:
   ```
   python3 main.py
   ```
3. Um arquivo SQLite `controle_estoque.db` será criado na mesma pasta.

## Observações
- O esquema da tabela segue o modelo fornecido no enunciado (campo `id_produto`, `nome`, `preco`, `quantidade`).
- Para enviar ao GitHub, crie um repositório e envie a pasta inteira.
