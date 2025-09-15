n_process = int(input("Enter number of processes: "))

ArrivalT = []
BurstT = []
Priority = []

for i in range(n_process):
    Pri = int(input(f"Enter Priority of P{i}: "))
    Priority.append(Pri)
    AT = int(input(f"Enter Arrival Time of P{i}: "))
    ArrivalT.append(AT)
    BT = int(input(f"Enter Burst Time of P{i}: "))
    BurstT.append(BT)

remaining = list(range(n_process))
completed = []
current_time = 0
gantt = []
BurstTcopy = BurstT.copy()
WT = [0] * n_process
TAT = [0] * n_process

while remaining:
    available = [p for p in remaining if ArrivalT[p] <= current_time]

    if available:
        # High value high priority
        p = max(available, key=lambda x: (Priority[x], -ArrivalT[x]))
        BurstTcopy[p] = BurstTcopy[p] - 1
        current_time += 1
        if BurstTcopy[p] == 0:
            TAT[p] = current_time - ArrivalT[p]
            WT[p] = TAT[p] - BurstT[p]
            gantt.append(f"P{p}")
            completed.append(p)
            remaining.remove(p)
        else:
            gantt.append(f"P{p}")
    else:
        # CPU idle
        gantt.append("Idle")
        current_time += 1

# Print Gantt chart sequence
print("\nGantt Chart Sequence:")
print(" -> ".join(gantt))

# Print process table
print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
for i in range(n_process):
    print(f"P{i}\t{ArrivalT[i]}\t{BurstT[i]}\t{WT[i]}\t{TAT[i]}")

# Average times
AWT = sum(WT) / n_process
ATT = sum(TAT) / n_process
print(f"\nAverage Waiting Time (AWT): {AWT:.2f}")
print(f"Average Turnaround Time (ATT): {ATT:.2f}")
