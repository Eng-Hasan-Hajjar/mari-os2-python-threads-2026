processes = [("P1", 5), ("P2", 3), ("P3", 8)]

time = 0
total_turnaround = 0

for name, burst in processes:
    time += burst
    print(f"{name} Turnaround = {time}")
    total_turnaround += time

print("Average Turnaround:", total_turnaround / len(processes))
