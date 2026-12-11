A **binary tree** is a hierarchical data structure where each node has **at most two children** (a left child and a right child). A **binary search tree (BST)** is a specialized binary tree that enforces an **ordering rule** on its values so lookups, insertions, and deletions stay fast.

---

## Key Differences

| Feature | Binary Tree | Binary Search Tree (BST) |
| --- | --- | --- |
| **Child limit** | At most 2 children per node (left, right) | At most 2 children per node (left, right) |
| **Value ordering** | None required | Left subtree values are less than the node; right subtree values are greater than the node |
| **Search time** | $O(n)$ in the worst case (must scan nodes) | $O(\log n)$ average, $O(n)$ worst case (if skewed like a linked list) |
| **Common uses** | Expression trees, syntax trees, heaps, general hierarchies | Fast search, sorted range queries, dynamic ordered sets |

---

## Core Concepts & Traversals

* **Root & Leaves:** The **root** is the top node; **leaf** nodes have no children.
* **Height:** The length of the longest path from a node down to a leaf. Balanced trees keep height near $\log_2(n)$; unbalanced trees can degrade to $n - 1$.
* **Traversals:**
* **Inorder (Left, Root, Right):** Visits nodes in **sorted ascending order** on a valid BST.
* **Preorder (Root, Left, Right):** Useful for copying/serializing a tree structure.
* **Postorder (Left, Right, Root):** Useful for deleting a tree or evaluating bottom-up expressions.



---

## Python Code Examples

### 1. Basic Binary Tree & Traversals

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder(node):
    if not node:
        return []
    return inorder(node.left) + [node.val] + inorder(node.right)


def preorder(node):
    if not node:
        return []
    return [node.val] + preorder(node.left) + preorder(node.right)


def postorder(node):
    if not node:
        return []
    return postorder(node.left) + postorder(node.right) + [node.val]


# Build a general binary tree (not sorted)
root = TreeNode(
    "A",
    left=TreeNode("B", TreeNode("D"), TreeNode("E")),
    right=TreeNode("C", right=TreeNode("F")),
)

print("Inorder:  ", inorder(root))    # ['D', 'B', 'E', 'A', 'C', 'F']
print("Preorder: ", preorder(root))   # ['A', 'B', 'D', 'E', 'C', 'F']
print("Postorder:", postorder(root))  # ['D', 'E', 'B', 'F', 'C', 'A']

```

### 2. Binary Search Tree (Insert, Search, Delete)

This example maintains the BST invariant (`left < node.val < right`) and handles the three deletion cases: leaf node, one child, and two children (replacing with the **inorder successor**, the smallest value in the right subtree).

```python
class BSTNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        self.root = self._insert(self.root, val)

    def _insert(self, node, val):
        if not node:
            return BSTNode(val)
        if val < node.val:
            node.left = self._insert(node.left, val)
        elif val > node.val:
            node.right = self._insert(node.right, val)
        return node  # Ignore duplicates

    def search(self, target):
        curr = self.root
        while curr:
            if target == curr.val:
                return True
            curr = curr.left if target < curr.val else curr.right
        return False

    def delete(self, val):
        self.root = self._delete(self.root, val)

    def _delete(self, node, val):
        if not node:
            return None
        if val < node.val:
            node.left = self._delete(node.left, val)
        elif val > node.val:
            node.right = self._delete(node.right, val)
        else:
            # Case 1 & 2: 0 or 1 child
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            # Case 3: 2 children -> swap with smallest in right subtree
            successor = self._min_node(node.right)
            node.val = successor.val
            node.right = self._delete(node.right, successor.val)
        return node

    def _min_node(self, node):
        while node.left:
            node = node.left
        return node

    def sorted_values(self):
        result = []

        def traverse(node):
            if not node:
                return
            traverse(node.left)
            result.append(node.val)
            traverse(node.right)

        traverse(self.root)
        return result


bst = BinarySearchTree()
for value in [50, 30, 70, 20, 40, 60, 80]:
    bst.insert(value)

print("Sorted:     ", bst.sorted_values())  # [20, 30, 40, 50, 60, 70, 80]
print("Find 60:    ", bst.search(60))         # True
print("Find 25:    ", bst.search(25))         # False

bst.delete(30)
print("After del 30:", bst.sorted_values()) # [20, 40, 50, 60, 70, 80]

```

---

## When to Watch Out for Skewness

If you insert already-sorted keys (like `1, 2, 3, 4, 5`) into a plain BST, every new node goes to the right child. The tree becomes a straight chain and operations slow down from $O(\log n)$ to $O(n)$. Self-balancing variants—such as **AVL trees** or **Red-Black trees**—automatically rotate nodes to keep height bounded around $O(\log n)$.
