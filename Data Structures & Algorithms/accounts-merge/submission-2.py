class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n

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
        
        # union p2 to p1 since p1 rank > p2
        if self.rank[p1] > self.rank[p2]:
            # assign p2s parent to be p1
            self.par[p2] = p1
            # inc p1's rank since we unioned new tree to it
            self.rank[p1] += self.rank[p2]
        # union p1 to p2 since p2 rank > p1
        else:
            # assign p1s parent to be p2 
            self.par[p1] = p2
            # inc p2's rank with p1's size
            self.rank[p2] += self.rank[p1]
        
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        emailToAcc = {} # email -> index of acc

        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in emailToAcc:
                    uf.union(i, emailToAcc[e])
                else:
                    emailToAcc[e] = i
        
        emailGroups = defaultdict(list) # index of acc -> list of emails
        for email, i in emailToAcc.items():
            leader = uf.find(i)
            emailGroups[leader].append(email)

        res = []
        for i, emails in emailGroups.items():
            name = accounts[i][0]
            res.append([name] + sorted(emailGroups[i]))
        return res



