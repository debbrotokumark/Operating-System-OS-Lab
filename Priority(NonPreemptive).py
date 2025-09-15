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

current_time = 0
TAT = [0] * n_process
WT = [0] * n_process
remaining = list(range(n_process))
gantt = []

while remaining:
    available = [p for p in remaining if ArrivalT[p] <= current_time]

    if available:
        # Pick the process with the highest priority (lowest number)
        p = min(available, key=lambda x: Priority[x])

        # If CPU was idle until this process arrived
        if current_time < ArrivalT[p]:
            gantt.append("Idle")
            current_time = ArrivalT[p]

        current_time += BurstT[p]

        TAT[p] = current_time - ArrivalT[p]

        WT[p] = TAT[p] - BurstT[p]

        # Execute process
        gantt.append(f"P{p}")

        remaining.remove(p)
    else:
        # CPU idle
        gantt.append("Idle")
        current_time += 1

# Output Gantt chart
print("\nGantt Chart Sequence:")
print(" -> ".join(gantt))

# Output process table
print("\nProcess\tAT\tBT\tPri\tWT\tTAT")
for i in range(n_process):
    print(f"P{i}\t{ArrivalT[i]}\t{BurstT[i]}\t{Priority[i]}\t{WT[i]}\t{TAT[i]}")

# Average times
AWT = sum(WT) / n_process
ATT = sum(TAT) / n_process
print(f"\nAverage Waiting Time (AWT): {AWT:.2f}")
print(f"Average Turnaround Time (ATT): {ATT:.2f}")
