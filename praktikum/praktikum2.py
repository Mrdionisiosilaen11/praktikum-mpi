## Nama Lengkap  :[Dionisio Silaen]
# NPM           :[237006011]
# Kelas         :[A]

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

send_val = rank * 5

gathered_data = comm.gather(send_val, root=0)

if rank == 0:
    print(f"Menjalankan dengan {size} proses...")
    print(f"Hasil gather di rank 0: {gathered_data}")