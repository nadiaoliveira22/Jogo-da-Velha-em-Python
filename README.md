# ❌ Jogo da Velha ⭕
### Projeto Final — Python Essentials 1 | Cisco Networking Academy

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Cisco NetAcad](https://img.shields.io/badge/Cisco-NetAcad-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-28a745?style=for-the-badge)

---

## 📋 Sobre o Projeto

Jogo da Velha (Tic-Tac-Toe) desenvolvido em **Python puro**, executado diretamente no terminal. O jogador humano (`O`) enfrenta o computador (`X`) em uma partida clássica de 3×3. O computador sempre abre a partida ocupando o centro do tabuleiro.

Este projeto é o **trabalho final do curso Python Essentials 1** da [Cisco Networking Academy (NetAcad)](https://www.netacad.com/), colocando em prática os fundamentos da linguagem aprendidos ao longo do curso.

---

## ▶️ Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/nome-do-repositorio.git
   cd nome-do-repositorio
   ```

2. Execute o jogo (sem dependências externas):
   ```bash
   python jogo_da_velha.py
   ```

> Requer apenas **Python 3.x** instalado. Nenhuma biblioteca externa é necessária.

---

## 🎮 Como Jogar

O tabuleiro é numerado de **1 a 9**, da esquerda para a direita, de cima para baixo:

```
+-------+-------+-------+
|       |       |       |
|   1   |   2   |   3   |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|   4   |   X   |   6   |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|   7   |   8   |   9   |
|       |       |       |
+-------+-------+-------+
```

- O **computador** (`X`) sempre começa ocupando a posição central (**5**)
- O **jogador** (`O`) escolhe uma posição digitando um número de 1 a 9
- As jogadas se alternam até haver um vencedor ou empate
- Jogadas inválidas (fora do intervalo ou em casa ocupada) são rejeitadas com aviso

---

## 🧠 Lógica do Jogo

O jogo é composto por **5 funções**, cada uma com responsabilidade clara:

| Função | Responsabilidade |
|---|---|
| `display_board(board)` | Renderiza o tabuleiro 3×3 no terminal |
| `enter_move(board)` | Lê, valida e aplica a jogada do jogador (`O`) |
| `make_list_of_free_fields(board)` | Retorna as posições ainda disponíveis no tabuleiro |
| `victory_for(board, sign)` | Verifica se um determinado símbolo (`X` ou `O`) venceu |
| `draw_move(board)` | Executa a jogada aleatória do computador (`X`) |

### Verificação de vitória

A função `victory_for` avalia todas as **8 combinações vencedoras** possíveis:
- 3 linhas horizontais
- 3 colunas verticais
- 2 diagonais

### Estratégia do computador

O computador escolhe sua jogada de forma **aleatória** entre as casas livres disponíveis, usando `randrange` do módulo `random`.

---

## 🐍 Conceitos de Python Aplicados

Este projeto consolida os principais fundamentos abordados no curso **Python Essentials 1**:

| Conceito | Aplicação no Projeto |
|---|---|
| Funções | Modularização completa da lógica do jogo |
| Listas e list comprehensions | Tabuleiro e geração de casas livres (`make_list_of_free_fields`) |
| Laços (`while`, `for`) | Loop principal do jogo e varredura do tabuleiro |
| Condicionais (`if/elif/else`) | Validação de jogadas e verificação de resultado |
| Tratamento de exceções (`try/except`) | Proteção contra entradas não numéricas |
| Módulo `random` | Jogada aleatória do computador |
| f-strings | Formatação da exibição do tabuleiro |
| Funções built-in (`any`, `all`) | Verificação elegante das linhas vencedoras |

---

## 📁 Estrutura do Projeto

```
📦 jogo-da-velha/
 ┣ 📄 jogo_da_velha.py   # Código completo do jogo
 ┗ 📄 README.md          # Documentação do projeto
```

---

## 📚 Sobre o Curso

**Python Essentials 1** é um curso introdutório oferecido gratuitamente pela **Cisco Networking Academy**, cobrindo os fundamentos da programação em Python:

- Sintaxe básica e tipos de dados
- Operadores e expressões
- Estruturas de controle de fluxo
- Funções e escopo de variáveis
- Coleções: listas, tuplas e dicionários
- Entrada e saída de dados

🔗 [Acesse o curso na NetAcad](https://www.netacad.com/courses/python-essentials-1)

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
