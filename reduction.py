# Weather Grid Scenario: Aggregating (summing) regional sensor arrays at HQ (Rank 0)
import numpy
from mpi4py import MPI

comm = MPI.COMM_WORLD
size = comm.size
rank = comm.rank

array_size = 10
recvdata = numpy.zeros(array_size, dtype=int)
senddata = (rank + 1) * numpy.arange(array_size, dtype=int)

print(f"[Station {rank}] Sending local data {senddata}")

comm.Reduce(senddata, recvdata, root=0, op=MPI.SUM)
print(f"[Station {rank}] After Reduce: total data = {recvdata}")