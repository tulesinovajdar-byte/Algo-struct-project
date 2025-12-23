import heapq

class Book:
    def __init__(self, book_id, title, author, year, loc):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.loc = loc
        
    def __repr__(self):
        return f"[ID: {self.book_id}] {self.title} - {self.author} ({self.year})"

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def pop(self):
        if not self.head:
            return None
        data = self.head.data
        self.head = self.head.next
        self.size -= 1
        return data

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.queue:
            return None
        return self.queue.pop(0)

class HashTable:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, key):
        return sum(ord(char) for char in key) % self.capacity

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def search(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]
        for k, v in bucket:
            if k == key:
                return v
        return None

class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, book):
        if not self.root:
            self.root = BSTNode(book.book_id, book)
        else:
            self._insert_rec(self.root, book)

    def _insert_rec(self, node, book):
        if book.book_id < node.key:
            if node.left is None:
                node.left = BSTNode(book.book_id, book)
            else:
                self._insert_rec(node.left, book)
        elif book.book_id > node.key:
            if node.right is None:
                node.right = BSTNode(book.book_id, book)
            else:
                self._insert_rec(node.right, book)

    def search(self, book_id):
        return self._search_rec(self.root, book_id)

    def _search_rec(self, node, book_id):
        if node is None or node.key == book_id:
            return node
        if book_id < node.key:
            return self._search_rec(node.left, book_id)
        return self._search_rec(node.right, book_id)

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.book = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, title, book):
        node = self.root
        for char in title.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.book = book

    def search_prefix(self, prefix):
        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]
        return self._collect(node)

    def _collect(self, node):
        res = []
        if node.is_end:
            res.append(node.book)
        for char in node.children:
            res.extend(self._collect(node.children[char]))
        return res

class Graph:
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v, w):
        if u not in self.adj: self.adj[u] = []
        if v not in self.adj: self.adj[v] = []
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def dijkstra(self, start, end):
        if start not in self.adj or end not in self.adj:
            return None, float('inf')

        dist = {node: float('inf') for node in self.adj}
        prev = {node: None for node in self.adj}
        dist[start] = 0
        pq = [(0, start)]

        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            if u == end:
                break
            for v, w in self.adj[u]:
                new_dist = d + w
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    prev[v] = u
                    heapq.heappush(pq, (new_dist, v))
        
        path = []
        curr = end
        if dist[end] == float('inf'):
            return None, float('inf')
            
        while curr is not None:
            path.append(curr)
            curr = prev[curr]
        
        return path[::-1], dist[end]

def quick_sort(arr, key=lambda x: x):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if key(x) < key(pivot)]
    mid = [x for x in arr if key(x) == key(pivot)]
    right = [x for x in arr if key(x) > key(pivot)]
    return quick_sort(left, key) + mid + quick_sort(right, key)

class Library:
    def __init__(self):
        self.books = []
        self.bst = BST()
        self.trie = Trie()
        self.users = HashTable()
        self.history = Stack()
        self.requests = Queue()
        self.map = Graph()
        self.init_data()    