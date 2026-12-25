# Weather Grid Scenario: Organizing weather stations into a 2D Cartesian grid to find neighbors
from mpi4py import MPI
import numpy as np

UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3
neighbour_processes = [0, 0, 0, 0]

if __name__ == "__main__":
    comm = MPI.COMM_WORLD
    rank = comm.rank
    size = comm.size

    grid_row = int(np.floor(np.sqrt(comm.size)))
    grid_column = comm.size // grid_row

    if grid_row * grid_column > size:
        grid_column -= 1
    if grid_row * grid_column > size:
        grid_row -= 1

    if rank == 0:
        print(f"Building a {grid_row} x {grid_column} weather station grid topology:")

    cartesian_communicator = comm.Create_cart(
        (grid_row, grid_column),
        periods=(True, True),
        reorder=True
    )
    my_mpi_row, my_mpi_col = cartesian_communicator.Get_coords(cartesian_communicator.rank)

    neighbour_processes[UP], neighbour_processes[DOWN] = cartesian_communicator.Shift(0, 1)
    neighbour_processes[LEFT], neighbour_processes[RIGHT] = cartesian_communicator.Shift(1, 1)

    print(
        f"Station = {rank} | row = {my_mpi_row} | column = {my_mpi_col}\n"
        f"----> UP = {neighbour_processes[UP]}\n"
        f"      DOWN = {neighbour_processes[DOWN]}\n"
        f"      LEFT = {neighbour_processes[LEFT]}\n"
        f"      RIGHT = {neighbour_processes[RIGHT]}\n"
    )