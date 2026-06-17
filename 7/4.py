queue1 = [("P1", 5), ("P2", 3)]
queue2 = []
quantum = 2

while queue1:
    name, burst = queue1.pop(0)

    if burst > quantum:
        print(f"{name} moved to Q2")
        queue2.append((name, burst - quantum))
    else:
        print(f"{name} finished in Q1")

print("Queue 2:", queue2)
