# Nama Lengkap: [Dionisio Silaen]
# NPM         : [237006011]
# Kelas       : [A]

from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

my_val = rank * 7 + 3
max_val = comm.reduce(my_val, op=MPI.MAX, root=0)

if rank == 0:
    print("--- BAGIAN A: REDUCE ---")
    print(f"[REDUCE-MAX] Nilai maksimum global adalah: {max_val}\n")

comm.Barrier()

val_for_avg = rank + 1
global_sum = comm.allreduce(val_for_avg, op=MPI.SUM)
global_avg = global_sum / size

print(f"--- BAGIAN B: ALLREDUCE (AVG) ---")
print(f"[ALLREDUCE-AVG] Rank {rank}: Total Sum = {global_sum}, Rata-rata Global = {global_avg:.2f}\n")

comm.Barrier()

rng = np.random.default_rng(seed=12345 + rank)
local_sum = np.sum(rng.random(1000))
total_sum = comm.allreduce(local_sum, op=MPI.SUM)

if rank == 0:
    print(f"--- BAGIAN C: ALLREDUCE (SUM SKALA BESAR) ---")
    print(f"[ALLREDUCE-SUM] Total dari {size*1000} bilangan acak adalah: {total_sum:.6f}")