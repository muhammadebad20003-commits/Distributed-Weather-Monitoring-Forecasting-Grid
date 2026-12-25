# Weather Grid Scenario: HQ (Rank 0) broadcasts a base alert threshold to all stations
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank == 0:
    variable_to_share = 100
else:
    variable_to_share = None

variable_to_share = comm.bcast(variable_to_share, root=0)
print(f"[Station {rank}] Received broadcast alert threshold = {variable_to_share}")