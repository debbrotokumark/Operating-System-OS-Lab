n_process = int(input("Enter number of processes: "))

ArrivalT = []
BurstT = []

for i in range(n_process):
    AT = int(input(f"Enter Arrival Time of P{i}: "))
    ArrivalT.append(AT)
    BT = int(input(f"Enter Burst Time of P{i}: "))
    BurstT.append(BT)

remaining = list(range(n_process))
completed = []
current_time = 0
gantt = []
waiting_time = [0] * n_process
turnaround_time = [0] * n_process

while remaining:
    # Select all processes that have arrived
    available = [p for p in remaining if ArrivalT[p] <= current_time]

    if available:
        # Pick the one with shortest burst time
        p = min(available, key=lambda x: BurstT[x])
        waiting_time[p] = current_time - ArrivalT[p]
        current_time += BurstT[p]
        turnaround_time[p] = waiting_time[p] + BurstT[p]
        gantt.append(f"P{p}")
        completed.append(p)
        remaining.remove(p)
    else:
        # CPU idle
        gantt.append("Idle")
        current_time += 1  # move time forward

# Print Gantt chart sequence
print("\nGantt Chart Sequence:")
print(" -> ".join(gantt))

# Print process table
print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
for i in range(n_process):
    print(f"P{i}\t{ArrivalT[i]}\t{BurstT[i]}\t{waiting_time[i]}\t{turnaround_time[i]}")

# Average times
AWT = sum(waiting_time) / n_process
ATT = sum(turnaround_time) / n_process
print(f"\nAverage Waiting Time (AWT): {AWT:.2f}")
print(f"Average Turnaround Time (ATT): {ATT:.2f}")
