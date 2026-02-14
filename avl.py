from no import No

class AVL:
    def __init__(self):
        self.root = None
        self.total_rotations = 0
        self.distinct_words = 0
        self.total_words_processed = 0
        self.discarded_words = 0

    def get_height(self, node):
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_right(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        self.total_rotations += 1
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        self.total_rotations += 1
        return y

    def insert(self, word, line):
        self.total_words_processed += 1
        self.root = self._insert(self.root, word, line)

    def _insert(self, node, word, line):
        if not node:
            self.distinct_words += 1
            new_node = No(word)
            new_node.add_line(line)
            return new_node

        if word < node.word:
            node.left = self._insert(node.left, word, line)
        elif word > node.word:
            node.right = self._insert(node.right, word, line)
        else:
            # Word already exists
            if line in node.lines:
                self.discarded_words += 1
            else:
                node.add_line(line)
            return node

        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
        balance = self.get_balance(node)

        # Left Left
        if balance > 1 and word < node.left.word:
            return self.rotate_right(node)
        # Right Right
        if balance < -1 and word > node.right.word:
            return self.rotate_left(node)
        # Left Right
        if balance > 1 and word > node.left.word:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        # Right Left
        if balance < -1 and word < node.right.word:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def search(self, word):
        return self._search(self.root, word)

    def _search(self, node, word):
        if not node or node.word == word:
            return node
        if word < node.word:
            return self._search(node.left, word)
        return self._search(node.right, word)

    def remove(self, word, line):
        self.root = self._remove(self.root, word, line)

    def _remove(self, node, word, line):
        if not node:
            return node

        if word < node.word:
            node.left = self._remove(node.left, word, line)
        elif word > node.word:
            node.right = self._remove(node.right, word, line)
        else:
            # Word found
            is_empty = node.remove_line(line)
            if not is_empty:
                return node
            
            # Node needs to be removed
            self.distinct_words -= 1
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            temp = self._get_min_value_node(node.right)
            node.word = temp.word
            node.lines = temp.lines
            node.right = self._remove_node(node.right, temp.word)

        if not node:
            return node

        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
        balance = self.get_balance(node)

        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.rotate_right(node)
        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.rotate_left(node)
        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def _remove_node(self, node, word):
        # Helper for standard AVL node removal when replacing
        if not node:
            return node
        if word < node.word:
            node.left = self._remove_node(node.left, word)
        elif word > node.word:
            node.right = self._remove_node(node.right, word)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            temp = self._get_min_value_node(node.right)
            node.word = temp.word
            node.lines = temp.lines
            node.right = self._remove_node(node.right, temp.word)
        
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
        balance = self.get_balance(node)
        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.rotate_right(node)
        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.rotate_left(node)
        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        return node

    def _get_min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def prefix_search(self, prefix):
        results = []
        self._prefix_search(self.root, prefix, results)
        return results

    def _prefix_search(self, node, prefix, results):
        if not node:
            return
        if node.word.startswith(prefix):
            results.append(node.word)
        
        # Optimization: only go left if the node word could have children starting with prefix
        # or if the node word itself is greater than prefix
        self._prefix_search(node.left, prefix, results)
        self._prefix_search(node.right, prefix, results)

    def count_nodes(self, node):
        if not node:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def get_me(self, word):
        node = self.search(word)
        if not node:
            return -1
        left_count = self.count_nodes(node.left)
        right_count = self.count_nodes(node.right)
        me = left_count - right_count
        return 0 if me == 0 else me

    def get_most_frequent(self):
        most_frequent = [None, 0] # [word, count]
        self._get_most_frequent(self.root, most_frequent)
        return most_frequent[0]

    def _get_most_frequent(self, node, most_frequent):
        if not node:
            return
        count = len(node.lines)
        if count > most_frequent[1]:
            most_frequent[0] = node.word
            most_frequent[1] = count
        self._get_most_frequent(node.left, most_frequent)
        self._get_most_frequent(node.right, most_frequent)

    def get_inorder(self):
        nodes = []
        self._get_inorder(self.root, nodes)
        return nodes

    def _get_inorder(self, node, nodes):
        if not node:
            return
        self._get_inorder(node.left, nodes)
        nodes.append(node)
        self._get_inorder(node.right, nodes)
