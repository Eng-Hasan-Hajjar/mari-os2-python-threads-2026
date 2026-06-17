processes = [("P1", 5), ("P2", 3), ("P3", 8)]

waiting_time = 0
total_waiting = 0

print("Process\tBurst\tWaiting")

for name, burst in processes:
    print(f"{name}\t{burst}\t{waiting_time}")
    total_waiting += waiting_time
    waiting_time += burst

avg_waiting = total_waiting / len(processes)
print("Average Waiting Time:", avg_waiting)
