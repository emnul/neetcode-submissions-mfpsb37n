class UnionFind:
    def __init__(self, n):
        # we want to track parent and rank of disjoint sets
        self.par = {}
        self.rank = {}

        for i in range(1, n+1):
            self.par[i] = i
            self.rank[i] = 0

    # define method to find node's parent and return it
    def find(self, n) -> int:
        p = self.par[n]
        while p != self.par[p]:
            # path compression
            # set p's parent to its grandparent
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]

        return p
    
    # define method to union two nodes
    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)

        # if parents are the same we've found a cycle
        if p1 == p2:
            return False

        # union node with smaller rank to other node's parent
        if self.rank[p1] < self.rank[p2]:
            self.par[p1] = p2
        elif self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        else:
            self.par[p1] = p2
            self.rank[p2] += 1
        
        return True
        


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))
        for src, dst in edges:
            canUnion = uf.union(src, dst)
            if not canUnion:
                return [src, dst]
            





        