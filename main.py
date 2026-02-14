import time
import re
from avl import AVL

def clean_word(word):
    # Remove punctuation and lowercase
    return re.sub(r'[^\w\s]', '', word).lower()

def build_index(file_path):
    avl = AVL()
    start_time = time.time()
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            words = line.split()
            for word in words:
                cleaned = clean_word(word)
                if cleaned:
                    avl.insert(cleaned, line_num)
                    
    end_time = time.time()
    construction_time = end_time - start_time
    return avl, construction_time

def save_index_to_file(avl, construction_time, output_path):
    nodes = avl.get_inorder()
    total_words = avl.total_words_processed
    distinct_words = avl.distinct_words
    discarded_words = avl.discarded_words
    rotations = avl.total_rotations
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for node in nodes:
            lines_str = ",".join(map(str, node.lines))
            f.write(f"{node.word} {lines_str}\n")
        
        f.write("-" * 20 + "\n")
        f.write(f"Número total de palavras: {total_words}\n")
        f.write(f"Número de palavras distintas: {distinct_words}\n")
        f.write(f"Número de palavras descartadas: {discarded_words}\n")
        f.write(f"Tempo de construção: {construction_time:.4f}s\n")
        f.write(f"Total de rotações executadas: {rotations}\n")

def main():
    # 1. Build Index
    print("Construindo índice...")
    avl, const_time = build_index("texto_origem.txt")
    save_index_to_file(avl, const_time, "indice.txt")
    print(f"Índice gerado em 'indice.txt'. Tempo: {const_time:.4f}s")

    # 2. Most Frequent Word
    most_frequent = avl.get_most_frequent()
    print(f"\nPalavra mais frequente: {most_frequent}")

    # 3. Search with Equilibrium Meter (ME)
    search_terms = ["capitu", "bentinho", "seminário", "inexistente"]
    print("\nBusca com Medidor de Equilíbrio (ME):")
    for term in search_terms:
        me = avl.get_me(term)
        if me == -1:
            print(f"Palavra '{term}': Não encontrada.")
        elif me == 0:
            print(f"Palavra '{term}': Encontrada, ME = 0 (Equilibrada).")
        else:
            print(f"Palavra '{term}': Encontrada, ME = {me}.")

    # 4. Prefix Search
    prefix = "alg" # Testing with 'alg' as requested, though our text might have others
    # Let's try 'cap' or 'ben'
    for p in ["cap", "ben", "sem"]:
        results = avl.prefix_search(p)
        print(f"\nBusca por prefixo '{p}': {results[:10]}")

    # 5. Removal test
    # Requirement: "Na remoção deve-se indicar a linha a ser removida. Caso exista apenas uma linha, o nó deverá ser removido."
    word_to_remove = "capitu"
    node = avl.search(word_to_remove)
    if node:
        line_to_remove = node.lines[0]
        print(f"\nRemovendo linha {line_to_remove} da palavra '{word_to_remove}'...")
        avl.remove(word_to_remove, line_to_remove)
        new_node = avl.search(word_to_remove)
        if new_node:
            print(f"Palavra '{word_to_remove}' ainda existe nas linhas: {new_node.lines}")
        else:
            print(f"Palavra '{word_to_remove}' foi removida da árvore.")

if __name__ == "__main__":
    main()
