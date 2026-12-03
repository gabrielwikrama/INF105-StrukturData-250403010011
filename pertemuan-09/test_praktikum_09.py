import unittest
from praktikum_09 import BinaryTree, TreeNode, build_tree_from_traversal


class TestBinaryTree(unittest.TestCase):
    def setUp(self):
        self.tree = BinaryTree('A')
        self.tree.root.left = TreeNode('B')
        self.tree.root.right = TreeNode('C')
        self.tree.root.left.left = TreeNode('D')
        self.tree.root.left.right = TreeNode('E')
        self.tree.root.right.right = TreeNode('F')

    def test_structural_properties(self):
        self.assertEqual(self.tree.get_height(self.tree.root), 2)
        self.assertEqual(self.tree.count_nodes(self.tree.root), 6)
        self.assertEqual(self.tree.count_leaves(self.tree.root), 3)

    def test_dfs_traversals(self):
        self.assertEqual(
            self.tree.preorder_traversal(self.tree.root),
            ['A', 'B', 'D', 'E', 'C', 'F']
        )
        self.assertEqual(
            self.tree.inorder_traversal(self.tree.root),
            ['D', 'B', 'E', 'A', 'C', 'F']
        )
        self.assertEqual(
            self.tree.postorder_traversal(self.tree.root),
            ['D', 'E', 'B', 'F', 'C', 'A']
        )

    def test_bfs_traversal(self):
        self.assertEqual(
            self.tree.level_order_traversal(),
            ['A', 'B', 'C', 'D', 'E', 'F']
        )

    def test_tree_reconstruction(self):
        reconstructed_root = build_tree_from_traversal(
            ['A', 'B', 'D', 'E', 'C', 'F'],
            ['D', 'B', 'E', 'A', 'C', 'F']
        )
        temp_tree = BinaryTree()
        temp_tree.root = reconstructed_root
        self.assertEqual(
            temp_tree.postorder_traversal(temp_tree.root),
            ['D', 'E', 'B', 'F', 'C', 'A']
        )


if __name__ == '__main__':
    unittest.main()