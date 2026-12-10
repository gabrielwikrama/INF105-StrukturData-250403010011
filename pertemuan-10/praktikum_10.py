"""Implementasi Binary Search Tree (BST) Kustom & Simulasi Rotasi AVL."""


class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # 1. Telusuri posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Simpul ditemukan! Tangani 3 kasus penghapusan:
            # Kasus 1 (0 anak) & Kasus 2 (1 anak kanan)
            if node.left is None:
                return node.right
            # Kasus 2 (1 anak kiri)
            elif node.right is None:
                return node.left

            # Kasus 3 (2 anak): Cari In-Order Successor di subtree kanan
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)

        return node

    def get_height(self, node):
        """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1."""
        if node is None:
            return -1
        return 1 + max(self.get_height(node.left), self.get_height(node.right))

    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL = Height(Left) - Height(Right)."""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)


# ==========================================
# FUNGSI ROTASI AVL TREE
# ==========================================
def right_rotate(z):
    """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left (LL)."""
    y = z.left
    t3 = y.right

    # Lakukan rotasi pointer
    y.right = z
    z.left = t3
    return y


def left_rotate(z):
    """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right (RR)."""
    y = z.right
    t2 = y.left

    # Lakukan rotasi pointer
    y.left = z
    z.right = t2
    return y


if __name__ == "__main__":
    print("=== TUGAS 1: INSERT, IN-ORDER & SEARCH ===")
    bst = BinarySearchTree()
    data_awal = [50, 30, 70, 20, 40, 60, 80]
    for angka in data_awal:
        bst.insert(angka)

    print("Data awal:", data_awal)
    print("In-Order Traversal:", bst.inorder_traversal())
    print("Cari 40:", bst.search(40))
    print("Cari 99:", bst.search(99))

    print("\n=== TUGAS 2: DELETE 3 KASUS BATAS ===")
    bst.delete(20)
    print("Setelah hapus 20 (Leaf Node):", bst.inorder_traversal())

    bst.delete(30)
    print("Setelah hapus 30 (1 Anak):", bst.inorder_traversal())

    bst.delete(50)
    print("Setelah hapus 50 (2 Anak / Root):", bst.inorder_traversal())
    print("Root baru setelah 50 dihapus:", bst.root.key)

    print("\n=== TUGAS 3: SKEWED BST VS BALANCED BST & ROTASI AVL ===")
    bst_balanced = BinarySearchTree()
    for angka in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(angka)
    print(
        f"Balanced BST -> Height: {bst_balanced.get_height(bst_balanced.root)}, "
        f"BF Root: {bst_balanced.get_balance_factor(bst_balanced.root)}"
    )

    bst_skewed = BinarySearchTree()
    for angka in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(angka)
    print(
        f"Skewed BST (Sebelum Rotasi) -> Height: {bst_skewed.get_height(bst_skewed.root)}, "
        f"BF Root: {bst_skewed.get_balance_factor(bst_skewed.root)}"
    )

    # Simulasi rotasi bertahap pada Skewed BST [10..70] menjadi Balanced
    # Langkah 1: Rotasi kiri pada root (10 -> 20) & simpul bawah untuk menyeimbangkan
    bst_skewed.root.right.right.right.right = left_rotate(
        bst_skewed.root.right.right.right.right
    )  # 50-60-70 -> 60(50,70)
    bst_skewed.root.right.right = left_rotate(
        bst_skewed.root.right.right
    )  # 30-40-60 -> 40(30,60)
    bst_skewed.root = left_rotate(bst_skewed.root)  # 10-20-40 -> 20(10,40)
    bst_skewed.root = left_rotate(bst_skewed.root)  # 20-40-60 -> 40(20,60)

    print(
        f"Skewed BST (Setelah Rotasi AVL) -> Height: {bst_skewed.get_height(bst_skewed.root)}, "
        f"BF Root: {bst_skewed.get_balance_factor(bst_skewed.root)}, "
        f"Root Baru: {bst_skewed.root.key}"
    )