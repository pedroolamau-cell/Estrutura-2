# Índice Remissivo com Árvore AVL em Python

## Introdução

Este projeto tem como objetivo desenvolver um índice remissivo para um documento de texto, utilizando uma **Árvore AVL** (Adelson-Velsky e Landis) em Python. A escolha da árvore AVL se justifica pela necessidade de manter as palavras em ordem alfabética, garantir o balanceamento automático da estrutura e assegurar a eficiência das operações de inserção, consulta e remoção, características essenciais para um índice remissivo performático.

O problema do índice remissivo consiste em listar todas as palavras únicas de um texto, em ordem alfabética, e para cada palavra, registrar as linhas em que ela aparece. Para isso, foi necessário implementar uma lógica para desconsiderar a diferença entre letras maiúsculas e minúsculas, remover pontuações e garantir que cada linha seja registrada apenas uma vez por palavra, mesmo que a palavra apareça múltiplas vezes na mesma linha.

A solução foi desenhada com modularização, separando a estrutura do nó (`no.py`) da lógica da árvore AVL (`avl.py`) e do programa principal (`main.py`), que orquestra a construção e as operações do índice. A estrutura de dados principal é a árvore AVL, onde cada nó armazena uma palavra e uma lista de números de linha.

## Documentação do Código

### `no.py`

Este arquivo define a classe `No`, que representa um nó individual na árvore AVL. Cada nó contém:

- `word`: A palavra armazenada no nó (string).
- `lines`: Uma lista de inteiros, representando os números das linhas onde a palavra foi encontrada.
- `left`: Referência para o filho esquerdo do nó.
- `right`: Referência para o filho direito do nó.
- `height`: A altura do nó na árvore, utilizada para manter o balanceamento da AVL.

**Métodos:**

- `__init__(self, word)`: Construtor que inicializa um novo nó com a palavra fornecida, uma lista de linhas vazia e altura 1.
- `add_line(self, line)`: Adiciona um número de linha à lista `lines` do nó, garantindo que não haja duplicatas.
- `remove_line(self, line)`: Remove um número de linha da lista `lines`. Retorna `True` se a lista de linhas ficar vazia após a remoção, indicando que o nó pode ser removido da árvore.

### `avl.py`

Este arquivo implementa a classe `AVL`, que gerencia a árvore AVL e suas operações. Inclui métodos para inserção, busca, remoção, balanceamento (rotações), busca aproximada por prefixo, cálculo do medidor de equilíbrio (ME) e identificação da palavra mais frequente.

**Atributos:**

- `root`: O nó raiz da árvore AVL.
- `total_rotations`: Contador do número total de rotações realizadas para balanceamento.
- `distinct_words`: Contador de palavras distintas na árvore.
- `total_words_processed`: Contador do total de palavras processadas do texto de origem.
- `discarded_words`: Contador de palavras que foram repetidas na mesma linha e, portanto, descartadas para o índice.

**Métodos Principais:**

- `get_height(self, node)`: Retorna a altura de um nó.
- `get_balance(self, node)`: Calcula o fator de balanceamento de um nó (altura da subárvore esquerda - altura da subárvore direita).
- `rotate_right(self, y)`: Realiza uma rotação à direita para balancear a árvore.
- `rotate_left(self, x)`: Realiza uma rotação à esquerda para balancear a árvore.
- `insert(self, word, line)`: Insere uma palavra e o número da linha correspondente na árvore. Gerencia o balanceamento e as rotações necessárias.
- `_insert(self, node, word, line)`: Método recursivo auxiliar para a inserção.
- `search(self, word)`: Busca um nó pela palavra. Retorna o nó se encontrado, `None` caso contrário.
- `_search(self, node, word)`: Método recursivo auxiliar para a busca.
- `remove(self, word, line)`: Remove um número de linha de uma palavra. Se a palavra não tiver mais ocorrências, o nó é removido da árvore. Gerencia o balanceamento.
- `_remove(self, node, word, line)`: Método recursivo auxiliar para a remoção.
- `_get_min_value_node(self, node)`: Retorna o nó com o menor valor em uma subárvore (usado na remoção).
- `prefix_search(self, prefix)`: Retorna uma lista de palavras que começam com o prefixo dado.
- `_prefix_search(self, node, prefix, results)`: Método recursivo auxiliar para a busca por prefixo.
- `count_nodes(self, node)`: Conta o número de nós em uma subárvore (usado para o ME).
- `get_me(self, word)`: Calcula o Medidor de Equilíbrio (ME) para a palavra. Retorna 0 se ME for zero, o valor de ME se não for zero, e -1 se a palavra não for encontrada.
- `get_most_frequent(self)`: Retorna a palavra que aparece no maior número de linhas distintas.
- `_get_most_frequent(self, node, most_frequent)`: Método recursivo auxiliar para encontrar a palavra mais frequente.
- `get_inorder(self)`: Retorna uma lista de nós em ordem alfabética (percurso em-ordem).
- `_get_inorder(self, node, nodes)`: Método recursivo auxiliar para o percurso em-ordem.

### `main.py`

Este é o script principal que orquestra a criação do índice, a execução das operações e a geração do arquivo de saída.

**Funções:**

- `clean_word(word)`: Limpa uma palavra, removendo pontuações e convertendo para minúsculas.
- `build_index(file_path)`: Constrói a árvore AVL a partir de um arquivo de texto, inserindo cada palavra e sua linha. Retorna a árvore AVL e o tempo de construção.
- `save_index_to_file(avl, construction_time, output_path)`: Salva o índice remissivo completo em um arquivo de texto, incluindo as estatísticas finais (total de palavras, distintas, descartadas, tempo e rotações).
- `main()`: Função principal que coordena as etapas:
    1. Chama `build_index` para criar o índice a partir de `texto_origem.txt`.
    2. Chama `save_index_to_file` para exportar o índice para `indice.txt`.
    3. Demonstra a busca pela palavra mais frequente.
    4. Demonstra a busca com o Medidor de Equilíbrio (ME) para algumas palavras.
    5. Demonstra a busca aproximada por prefixo.
    6. Demonstra a remoção de uma linha de uma palavra e, se aplicável, a remoção do nó.

## Exemplos de Uso

Para executar o projeto, certifique-se de ter os arquivos `no.py`, `avl.py`, `main.py` e `texto_origem.txt` no mesmo diretório. Em seguida, execute `main.py`:

```bash
python3 main.py
```

### Exemplo de Saída (Console)

```
Construindo índice...
Índice gerado em 'indice.txt'. Tempo: X.XXXXs

Palavra mais frequente: [palavra_mais_frequente]

Busca com Medidor de Equilíbrio (ME):
Palavra 'capitu': Encontrada, ME = Y.
Palavra 'bentinho': Encontrada, ME = Z.
Palavra 'seminário': Encontrada, ME = 0 (Equilibrada).
Palavra 'inexistente': Não encontrada.

Busca por prefixo 'cap': ['capitu', 'capitulo', ...]

Removendo linha L da palavra 'palavra_exemplo'...
Palavra 'palavra_exemplo' ainda existe nas linhas: [L2, L3]
# Ou
Palavra 'palavra_exemplo' foi removida da árvore.
```

### Exemplo de Saída (`indice.txt`)

```
a 1,2,3
abaixo 5
... (todas as palavras em ordem alfabética com suas linhas)
--------------------
Número total de palavras: XXX
Número de palavras distintas: YYY
Número de palavras descartadas: ZZZ
Tempo de construção: X.XXXXs
Total de rotações executadas: RRR
```

Estes exemplos demonstram a funcionalidade do índice remissivo, incluindo a construção, busca, remoção e as funcionalidades extras solicitadas.
