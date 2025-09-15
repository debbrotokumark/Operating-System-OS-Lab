n_process = int(input("Enter number of processes: "))

ArrivalT = []
BurstT = []

for i in range(n_process):
    AT = int(input(f"Enter Arrival Time of P{i}: "))
    ArrivalT.append(AT)
    BT = int(input(f"Enter Burst Time of P{i}: "))
    BurstT.append(BT)

processes = list(range(n_process))
processes.sort(key=lambda x: ArrivalT[x])

current_time = 0
gantt = []
waiting_time = [0] * n_process
turnaround_time = [0] * n_process

for p in processes:
    if ArrivalT[p] > current_time:
        gantt.append('Idle')
        current_time = ArrivalT[p]

    # waiting time = current time - arrival time
    waiting_time[p] = current_time - ArrivalT[p]
    # process execution
    current_time += BurstT[p]
    turnaround_time[p] = waiting_time[p] + BurstT[p]
    gantt.append(f"P{p}")

# Print linear Gantt chart sequence
print("\nGantt Chart Sequence:")
print(" -> ".join(gantt))

# Compute and print ATT and AWT
AWT = sum(waiting_time) / n_process
ATT = sum(turnaround_time) / n_process

print("\nProcess\tArrival\t\t\tBurst\t\tWaiting\t\tTurnaround")
for i in range(n_process):
    print(f"P{i}\t\t\t{ArrivalT[i]}\t\t\t{BurstT[i]}\t\t\t{waiting_time[i]}\t\t\t{turnaround_time[i]}")

print(f"\nAverage Waiting Time (AWT): {AWT:.2f}")
print(f"Average Turnaround Time (ATT): {ATT:.2f}")
