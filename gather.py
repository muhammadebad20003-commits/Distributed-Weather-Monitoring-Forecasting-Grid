# Weather Grid Scenario: All stations send their local metrics back to HQ (Rank 0)
from mpi4py import MPI

comm = MPI.COMM_WORLD
size = comm.Get_size()
rank = comm.Get_rank()
data = (rank + 1) ** 2

data = comm.gather(data, root=0)
if rank == 0:
    print(f"[HQ Station {rank}] Receiving readings from all other stations...")
    for i in range(1, size):
        value = data[i]
        print(f"  [HQ Station {rank}] Received {value} from Station {i}")