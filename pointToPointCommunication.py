# Weather Grid Scenario: Direct alerts between specific weather stations
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank
print(f"[Station {rank}] Initialized.")

if rank == 0:
    data = 10000000
    destination_process = 4
    comm.send(data, dest=destination_process)
    print(f"[Station {rank}] Sending pressure reading {data} to Station {destination_process}")

if rank == 1:
    destination_process = 8
    data = "hello"
    comm.send(data, dest=destination_process)
    print(f"[Station {rank}] Sending message '{data}' to Station {destination_process}")

if rank == 4:
    data = comm.recv(source=0)
    print(f"[Station {rank}] Received pressure reading = {data}")

if rank == 8:
    data1 = comm.recv(source=1)
    print(f"[Station {rank}] Received message = {data1}")