from collections import deque

# Input
n_process = int(input("Enter number of processes: "))
ArrivalT, BurstT = [], []

for i in range(n_process):
    ArrivalT.append(int(input(f"Enter Arrival Time of P{i}: ")))
    BurstT.append(int(input(f"Enter Burst Time of P{i}: ")))

TimeQuantum = int(input("Enter Time Quantum: "))

# Initialization
remaining = BurstT.copy()
WT = [0] * n_process
TAT = [0] * n_process
current_time = 0
gantt = []
Queue = deque()

while True:
    # Add newly arrived processes
    for i in range(n_process):
        if current_time >= ArrivalT[i] and remaining[i] > 0 and i not in Queue:
            Queue.append(i)

    if not Queue:
        if all(r == 0 for r in remaining):
            break
        gantt.append("Idle")
        current_time += 1
        continue

    p = Queue.popleft()
    exec_time = min(TimeQuantum, remaining[p])
    gantt.append(f"P{p}")
    current_time += exec_time
    remaining[p] -= exec_time

    # Add processes that arrived while executing
    for i in range(n_process):
        if current_time >= ArrivalT[i] and remaining[i] > 0 and i not in Queue and i != p:
            Queue.append(i)

    if remaining[p] > 0:
        Queue.append(p)
    else:
        TAT[p] = current_time - ArrivalT[p]
        WT[p] = TAT[p] - BurstT[p]

# Output
print("\nGantt Chart:")
print(" -> ".join(gantt))

print("\nProcess\tAT\tBT\tTAT\tWT")
for i in range(n_process):
    print(f"P{i}\t{ArrivalT[i]}\t{BurstT[i]}\t{TAT[i]}\t{WT[i]}")

print(f"\nAverage TAT = {sum(TAT)/n_process:.2f}")
print(f"Average WT = {sum(WT)/n_process:.2f}")
