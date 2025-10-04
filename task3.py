import heapq

def min_cost(cables):
    heapq.heapify(cables)
    total_cost = 0


    while len(cables) > 1:
        a = heapq.heappop(cables)
        b = heapq.heappop(cables)
        cost = a + b
        total_cost += cost
        heapq.heappush(cables, cost)

    return total_cost

cables = [9, 7, 10, 12]
print(min_cost(cables))  
