# Weather Grid Scenario: Checking online status of every weather station (node)
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
print(f"[Weather Station {rank}] Online and reporting for duty!")