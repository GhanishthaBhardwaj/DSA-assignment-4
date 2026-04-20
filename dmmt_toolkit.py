# ----------- BINARY SEARCH TREE (BST) -----------

class BSTNode:
    def __init__(self, value):
        self.key = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert a new value into BST
    def insert(self, value):
        def _insert(node, value):
            if not node:
                return BSTNode(value)

            if value < node.key:
                node.left = _insert(node.left, value)
            else:
                node.right = _insert(node.right, value)

            return node

        self.root = _insert(self.root, value)

    # Search for a value in BST
    def search(self, value):
        def _search(node, value):
            if not node:
                return False

            if node.key == value:
                return True

            if value < node.key:
                return _search(node.left, value)

            return _search(node.right, value)

        return _search(self.root, value)

    # Inorder traversal (returns sorted list)
    def inorder(self):
        result = []

        def _inorder(node):
            if node:
                _inorder(node.left)
                result.append(node.key)
                _inorder(node.right)

        _inorder(self.root)
        return result

    # Delete a node from BST
    def delete(self, value):
        def _delete(node, value):
            if not node:
                return node

            if value < node.key:
                node.left = _delete(node.left, value)

            elif value > node.key:
                node.right = _delete(node.right, value)

            else:
                # Case 1: No child
                if not node.left and not node.right:
                    return None

                # Case 2: One child
                if not node.left:
                    return node.right

                if not node.right:
                    return node.left

                # Case 3: Two children
                successor = self.find_min(node.right)
                node.key = successor.key
                node.right = _delete(node.right, successor.key)

            return node

        self.root = _delete(self.root, value)

    # Find minimum value node
    def find_min(self, node):
        while node.left:
            node = node.left
        return node


# ----------- GRAPH ------------

class Graph:
    def __init__(self):
        self.adj_list = {}

    # Add a directed edge with weight
    def add_edge(self, source, destination, weight):
        if source not in self.adj_list:
            self.adj_list[source] = []

        self.adj_list[source].append((destination, weight))

    # Print graph structure
    def print_graph(self):
        for node in self.adj_list:
            print(node, "->", self.adj_list[node])

    # Breadth First Search (BFS)
    def bfs(self, start_node):
        visited = set()
        queue = [start_node]

        print("BFS:", end=" ")

        while queue:
            current = queue.pop(0)

            if current not in visited:
                print(current, end=" ")
                visited.add(current)

                for neighbor, _ in self.adj_list.get(current, []):
                    queue.append(neighbor)

        print()

    # Depth First Search (DFS)
    def dfs(self, start_node):
        visited = set()

        print("DFS:", end=" ")

        def _dfs(node):
            if node not in visited:
                print(node, end=" ")
                visited.add(node)

                for neighbor, _ in self.adj_list.get(node, []):
                    _dfs(neighbor)

        _dfs(start_node)
        print()


# ----------- HASH TABLE ------------

class HashTable:
    def __init__(self, table_size):
        self.size = table_size
        self.buckets = [[] for _ in range(table_size)]

    # Simple hash function
    def hash_function(self, key):
        return key % self.size

    # Insert key-value pair
    def insert(self, key, value):
        index = self.hash_function(key)
        self.buckets[index].append((key, value))

    # Get value by key
    def get(self, key):
        index = self.hash_function(key)

        for k, v in self.buckets[index]:
            if k == key:
                return v

        return None

    # Delete key-value pair
    def delete(self, key):
        index = self.hash_function(key)

        for i, (k, v) in enumerate(self.buckets[index]):
            if k == key:
                self.buckets[index].pop(i)
                return

    # Display hash table
    def display(self):
        for i, bucket in enumerate(self.buckets):
            print(i, "->", bucket)


# ----------- MAIN PROGRAM ------------

if __name__ == "__main__":

    print("\n===== BST TEST =====")
    bst = BST()

    values = [50, 30, 70, 20, 40, 60, 80]
    for val in values:
        bst.insert(val)

    print("Inorder:", bst.inorder())

    print("Search 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    # Delete leaf node
    bst.delete(20)
    print("After deleting 20:", bst.inorder())

    # Create one-child case
    bst.insert(65)
    bst.delete(60)
    print("After deleting 60:", bst.inorder())

    # Delete node with two children
    bst.delete(30)
    print("After deleting 30:", bst.inorder())


    print("\n===== GRAPH TEST =====")
    graph = Graph()

    edges = [
        ("A", "B", 2), ("A", "C", 4),
        ("B", "D", 7), ("B", "E", 3),
        ("C", "E", 1), ("C", "F", 8),
        ("D", "F", 5), ("E", "D", 2),
        ("E", "F", 6)
    ]

    for src, dest, weight in edges:
        graph.add_edge(src, dest, weight)

    graph.print_graph()
    graph.bfs("A")
    graph.dfs("A")


    print("\n===== HASH TABLE TEST =====")
    hash_table = HashTable(5)

    keys = [10, 15, 20, 7, 12]
    for k in keys:
        hash_table.insert(k, k * 10)

    hash_table.display()

    print("Get 10:", hash_table.get(10))
    print("Get 15:", hash_table.get(15))
    print("Get 7:", hash_table.get(7))

    hash_table.delete(15)
    print("After deleting 15:")
    hash_table.display()