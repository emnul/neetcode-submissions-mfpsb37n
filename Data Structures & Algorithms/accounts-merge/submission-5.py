class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n + 1)]
        self.rank = [0] * (n + 1)

    def find(self, n):
        p = self.par[n]
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p
    
    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)

        if p1 == p2:
            return False
        
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2
        else:
            self.rank[p1] += 1
            self.par[p2] = p1
        
        return True
    
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emailToIdx = collections.defaultdict(int) # email -> acctIdx
        uf = UnionFind(len(accounts))

        for i, emails in enumerate(accounts):
            for e in emails[1:]:
                if e not in emailToIdx:
                    emailToIdx[e] = i
                else:
                    uf.union(i, emailToIdx[e]) # union current index and index of first appearance of email
        
        mergedEmails = collections.defaultdict(list) # idx -> list of emails
        for e, i in emailToIdx.items():
            p = uf.find(i)
            mergedEmails[p].append(e)
        
        res = []
        for i, e in mergedEmails.items():
            res.append([accounts[i][0]] + sorted(e))
        
        return res





