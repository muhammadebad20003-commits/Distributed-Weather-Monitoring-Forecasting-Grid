# Weather Grid Scenario: Two stations exchanging wind data without blocking (avoiding deadlock)
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank
print(f"[Station {rank}] Ready for exchange.")

if rank == 1:
    data_send = "a"
    destination_process = 5
    source_process = 5

    data_received = comm.recv(source=source_process)
    comm.send(data_send, dest=destination_process)

    print(f"[Station {rank}] Sent '{data_send}' to Station {destination_process}")
    print(f"[Station {rank}] Received = '{data_received}'")

if rank == 5:
    data_send = "b"
    destination_process = 1
    source_process = 1

    comm.send(data_send, dest=destination_process)
    data_received = comm.recv(source=source_process)

    print(f"[Station {rank}] Sent '{data_send}' to Station {destination_process}")
    print(f"[Station {rank}] Received = '{data_received}'")