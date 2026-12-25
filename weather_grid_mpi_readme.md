# Distributed Weather Monitoring & Forecasting Grid (MPI4Py)

This project demonstrates **Message Passing Interface (MPI)** parallel programming concepts in Python using `mpi4py`, organized under a single real-world scenario: a **Distributed Weather Monitoring & Forecasting Grid**.

In this scenario, each MPI process (`rank`) represents a **Weather Station** on a network, with **Rank 0** acting as the **Headquarters (HQ)**.

## Prerequisites

Make sure you have Python, an MPI implementation (such as Microsoft MPI on Windows or OpenMPI/MPICH on Linux/macOS), `mpi4py`, and `numpy` installed:

```bash
pip install mpi4py numpy
```

## Project Structure & How to Run

Run each script using `mpiexec` (or `mpirun`) followed by `-n <number_of_processes>`:

| File | Scenario Role | Run Command |
| :--- | :--- | :--- |
| `helloworld_MPI.py` | **Station Check-In:** Every weather station reports online with its rank ID. | `mpiexec -n 4 python helloworld_MPI.py` |
| `pointToPointCommunication.py` | **Direct Alerts:** Specific stations send pressure/message data directly to other stations (e.g., 0 -> 4, 1 -> 8). | `mpiexec -n 9 python pointToPointCommunication.py` |
| `deadLockProblems.py` | **Safe Exchange:** Two stations (1 and 5) exchange data with `send`/`recv` ordered to avoid deadlocks. | `mpiexec -n 6 python deadLockProblems.py` |
| `broadcast.py` | **Global Alert:** HQ (Rank 0) broadcasts a single threshold value (`100`) to all stations. | `mpiexec -n 4 python broadcast.py` |
| `scatter.py` | **Sector Assignment:** HQ (Rank 0) distributes unique sector IDs from a list to each station. | `mpiexec -n 10 python scatter.py` |
| `gather.py` | **Report Collection:** All stations send their computed readings back to HQ (Rank 0). | `mpiexec -n 4 python gather.py` |
| `alltoall.py` | **Peer Data Swap:** Every weather station exchanges sensor arrays with every other station. | `mpiexec -n 4 python alltoall.py` |
| `reduction.py` | **Regional Aggregation:** Sensor arrays from all stations are summed together at HQ (`MPI.SUM`). | `mpiexec -n 4 python reduction.py` |
| `virtualTopology.py` | **2D Weather Grid:** Organizes stations into a 2D Cartesian grid so each finds its UP, DOWN, LEFT, and RIGHT neighbors. | `mpiexec -n 4 python virtualTopology.py` |

## Notes

- In `reduction.py`, `dtype=int` is used instead of the deprecated `dtype=numpy.int` so it runs cleanly on modern NumPy versions.
- For `pointToPointCommunication.py`, use at least **9 processes** (`-n 9`) because it communicates with Rank 8.
- For `deadLockProblems.py`, use at least **6 processes** (`-n 6`) because it communicates with Rank 5.
- For `scatter.py`, use **10 processes** (`-n 10`) to match the 10-element list.