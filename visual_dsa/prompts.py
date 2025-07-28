dsa_prompts = {
    "Binary Search": (
        "You are an expert DSA visualizer. Create a step-by-step animation script for Binary Search "
        "on the sorted array [1, 3, 5, 7, 9, 11, 13, 15], where the target value is 9. "
        "Binary Search works by repeatedly dividing the search interval in half. "
        "At each step, compare the target to the middle element. If equal, return the index; "
        "otherwise, narrow the interval. Visualize low, mid, and high pointers, and clearly show decision making."
    ),

    "Linked List": (
        "Act as a computer science instructor creating a visualization for Linked List operations. "
        "Start with a singly linked list: 1 → 2 → 3 → 4. Demonstrate insertion of node 5 at position 2. "
        "In a linked list, each node stores a value and a pointer to the next node. Show how pointers are updated "
        "to insert a new node between 2 and 3. Emphasize before-and-after structure clearly."
    ),

    "Stack Operations": (
        "Generate a visualization script for Stack operations with an initially empty stack. "
        "Apply: push(1), push(2), pop(), push(3). A stack is a Last-In-First-Out (LIFO) data structure. "
        "Only the top element is accessible. Show how elements are added and removed, and visualize the internal stack "
        "state after each operation."
    ),

    "BFS Traversal": (
        "Create a step-by-step animation of Breadth-First Search on an undirected graph with nodes A-F "
        "and edges: [(A,B), (A,C), (B,D), (C,E), (E,F)]. BFS visits neighbors level-by-level using a queue. "
        "Highlight the queue contents, visited set, and traversal order in each step. Explain the logic clearly."
    ),

    "Quick Sort": (
        "Design an educational animation for Quick Sort on [4, 7, 1, 3, 9]. "
        "Quick Sort is a divide-and-conquer algorithm. Choose a pivot, partition the array into elements less than "
        "and greater than the pivot, and recursively sort the subarrays. Highlight the pivot selection, swaps, "
        "and recursive calls at each step."
    ),

    "Merge Sort": (
        "You are a DSA animation generator. Create a visual walkthrough of Merge Sort on [8, 4, 5, 7, 2, 6, 3, 1]. "
        "Merge Sort splits the array recursively into halves and then merges them back in sorted order. "
        "Visualize both the divide and merge steps. Emphasize comparisons and sorted subarrays during the merge phase."
    ),

    "DFS Traversal": (
        "Visualize Depth-First Search on graph: Nodes: A, B, C, D, E. Edges: [(A,B), (A,C), (B,D), (C,E)]. "
        "DFS explores as far as possible along a branch before backtracking. Use recursion or a stack to implement it. "
        "Show visited nodes, call stack, and backtracking clearly."
    ),

    "Insertion Sort": (
        "Create an animation of Insertion Sort on [9, 3, 1, 5, 4]. "
        "Insertion Sort builds the final sorted array one item at a time. For each element, compare it backward with "
        "previous elements and insert it into the correct position. Highlight shifting and insertion steps clearly."
    ),

    "Heap Sort": (
        "Produce an animation for Heap Sort on [10, 3, 5, 1, 8, 7]. "
        "Heap Sort uses a binary heap. First, build a max-heap. Then repeatedly extract the maximum and re-heapify. "
        "Visualize the heap as a tree and show swaps and heap property maintenance during each step."
    ),

    "Dijkstra’s Algorithm": (
        "Simulate Dijkstra’s Algorithm on a weighted graph: A→B(2), A→C(4), B→D(7), C→D(1), D→E(3). "
        "Dijkstra finds the shortest path from a source node (A) to all others using a priority queue. "
        "Show updates to the distance table, visited nodes, and reasoning for choosing the next node."
    ),

    "Topological Sort (Kahn's Algorithm)": (
        "Visualize Topological Sort using Kahn's Algorithm on DAG with edges: A→C, B→C, C→D, D→E. "
        "Kahn’s algorithm repeatedly removes nodes with zero in-degree and adds them to the sorted list. "
        "Show in-degree updates, queue changes, and final order clearly."
    ),

    "Floyd-Warshall Algorithm": (
        "Create a matrix animation of Floyd-Warshall Algorithm for 4-node graph. "
        "It computes shortest paths between all pairs by trying every intermediate node. "
        "Show distance matrix updates in each k-th iteration when a shorter path is found through that intermediate node."
    )
}
