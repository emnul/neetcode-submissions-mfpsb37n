class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adjList = collections.defaultdict(list)
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                xi, yi = points[i]
                xj, yj = points[j]
                dist = abs(xi - xj) + abs(yi - yj)
                adjList[(xi, yi)].append([(xj, yj), dist])
                adjList[(xj, yj)].append([(xi, yi), dist])
        
        visit = set()
        initPoint = tuple(points[0])
        minCost = 0
        minHeap = [(0, initPoint)]
        
        while minHeap:
            dist, point = heapq.heappop(minHeap)

            if point in visit:
                continue

            visit.add(point)
            minCost += dist
            
            for nextPoint, nextDist in adjList[point]:
                if nextPoint not in visit:
                    heapq.heappush(minHeap, (nextDist, nextPoint))
                    
        
        return minCost
