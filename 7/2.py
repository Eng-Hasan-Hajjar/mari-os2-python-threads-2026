from collections import deque

processes = deque([("P1", 5), ("P2", 3), ("P3", 8)])
quantum = 2

while processes:
    name, burst = processes.popleft()

    if burst > quantum:
        print(f"{name} executes for {quantum}")
        processes.append((name, burst - quantum))
    else:
        print(f"{name} finishes")
