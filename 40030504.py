import tkinter as tk
from tkinter import ttk
import math

# =====================================================
# DATA STRUCTURES IMPLEMENTATIONS
# =====================================================

class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.items:
            return self.items.pop()
        return None

    def get_all(self):
        return self.items


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if self.items:
            return self.items.pop(0)
        return None

    def get_all(self):
        return self.items


class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.heap.sort(reverse=True)

    def extract(self):
        if self.heap:
            return self.heap.pop(0)
        return None


class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.heap.sort()

    def extract(self):
        if self.heap:
            return self.heap.pop(0)
        return None


# ================= BST =================

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def insert(self, root, key):
        if not root:
            return BSTNode(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        return root


# ================= AVL =================

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def insert(self, root, key):
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.height(root.left), self.height(root.right))

        balance = self.balance(root)

        if balance > 1 and key < root.left.key:
            return self.rotate_right(root)

        if balance < -1 and key > root.right.key:
            return self.rotate_left(root)

        if balance > 1 and key > root.left.key:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)

        if balance < -1 and key < root.right.key:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)

        return root

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        return self.height(node.left) - self.height(node.right)

    def rotate_left(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y

    def rotate_right(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        z.height = 1 + max(self.height(z.left), self.height(z.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y


# =====================================================
# GUI
# =====================================================

class App:

    def create_minheap_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Min Heap")

        self.minheap = MinHeap()

        entry = ttk.Entry(tab)
        entry.pack()

        canvas = tk.Canvas(tab, bg="white")
        canvas.pack(fill="both", expand=True)

        def insert():
            try:
                value = int(entry.get())
                self.minheap.insert(value)
                canvas.delete("all")
                self.draw_heap(canvas, self.minheap.heap)
            except:
                pass

        def extract():
            self.minheap.extract()
            canvas.delete("all")
            self.draw_heap(canvas, self.minheap.heap)

        ttk.Button(tab, text="Insert", command=insert).pack()
        ttk.Button(tab, text="Extract Min", command=extract).pack()

    def draw_heap(self, canvas, heap):
        for i, value in enumerate(heap):
            x = 500 + (i - len(heap) // 2) * 60
            y = 80 + (i // 8) * 80

            canvas.create_oval(x - 20, y - 20, x + 20, y + 20, fill="lightgreen")
            canvas.create_text(x, y, text=str(value))

            parent = (i - 1) // 2
            if i != 0:
                px = 500 + (parent - len(heap) // 2) * 60
                py = 80 + (parent // 8) * 80
                canvas.create_line(px, py, x, y)

    def create_maxheap_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Max Heap")

        self.maxheap = MaxHeap()

        entry = ttk.Entry(tab)
        entry.pack()

        canvas = tk.Canvas(tab, bg="white")
        canvas.pack(fill="both", expand=True)

        def insert():
            try:
                value = int(entry.get())
                self.maxheap.insert(value)
                canvas.delete("all")
                self.draw_heap(canvas, self.maxheap.heap)
            except:
                pass

        def extract():
            self.maxheap.extract()
            canvas.delete("all")
            self.draw_heap(canvas, self.maxheap.heap)

        ttk.Button(tab, text="Insert", command=insert).pack()
        ttk.Button(tab, text="Extract Max", command=extract).pack()

    def __init__(self, root):
        self.root = root
        root.title("Advanced Data Structures Visualizer")
        root.geometry("1000x700")

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True)

        self.create_stack_tab()
        self.create_queue_tab()
        self.create_bst_tab()
        self.create_avl_tab()
        self.create_maxheap_tab()
        self.create_minheap_tab()

    # ================= STACK TAB =================

    def create_stack_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Stack")

        self.stack = Stack()

        entry = ttk.Entry(tab)
        entry.pack()

        output = tk.Text(tab, height=10)
        output.pack()

        def push():
            value = entry.get()
            self.stack.push(value)
            output.insert(tk.END, f"Pushed: {value}\n")

        def pop():
            value = self.stack.pop()
            output.insert(tk.END, f"Popped: {value}\n")

        ttk.Button(tab, text="Push", command=push).pack()
        ttk.Button(tab, text="Pop", command=pop).pack()

    # ================= QUEUE TAB =================

    def create_queue_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Queue")

        self.queue = Queue()

        entry = ttk.Entry(tab)
        entry.pack()

        output = tk.Text(tab, height=10)
        output.pack()

        def enqueue():
            value = entry.get()
            self.queue.enqueue(value)
            output.insert(tk.END, f"Enqueued: {value}\n")

        def dequeue():
            value = self.queue.dequeue()
            output.insert(tk.END, f"Dequeued: {value}\n")

        ttk.Button(tab, text="Enqueue", command=enqueue).pack()
        ttk.Button(tab, text="Dequeue", command=dequeue).pack()

    # ================= BST TAB =================

    def create_bst_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="BST")

        self.bst = BST()
        self.bst_root = None

        entry = ttk.Entry(tab)
        entry.pack()

        canvas = tk.Canvas(tab, bg="white")
        canvas.pack(fill="both", expand=True)

        def insert():
            try:
                value = int(entry.get())
                self.bst_root = self.bst.insert(self.bst_root, value)
                canvas.delete("all")
                self.draw_tree(canvas, self.bst_root, 500, 50, 200)
            except:
                pass

        ttk.Button(tab, text="Insert", command=insert).pack()

    # ================= AVL TAB =================

    def create_avl_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="AVL")

        self.avl = AVL()
        self.avl_root = None

        entry = ttk.Entry(tab)
        entry.pack()

        canvas = tk.Canvas(tab, bg="white")
        canvas.pack(fill="both", expand=True)

        def insert():
            try:
                value = int(entry.get())
                self.avl_root = self.avl.insert(self.avl_root, value)
                canvas.delete("all")
                self.draw_tree(canvas, self.avl_root, 500, 50, 200)
            except:
                pass

        ttk.Button(tab, text="Insert", command=insert).pack()

    # ================= TREE DRAW FUNCTION =================

    def draw_tree(self, canvas, node, x, y, offset):
        if not node:
            return

        canvas.create_oval(x-20, y-20, x+20, y+20, fill="lightblue")
        canvas.create_text(x, y, text=str(node.key))

        if node.left:
            canvas.create_line(x, y, x-offset, y+80)
            self.draw_tree(canvas, node.left, x-offset, y+80, offset//2)

        if node.right:
            canvas.create_line(x, y, x+offset, y+80)
            self.draw_tree(canvas, node.right, x+offset, y+80, offset//2)


# =====================================================
# RUN APP
# =====================================================

root = tk.Tk()
app = App(root)
root.mainloop()
