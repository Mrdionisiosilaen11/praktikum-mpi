# Nama Lengkap  :[Dionisio Silaen]
# NPM           :[237006011]
# Kelas         :[A]


from mpi4py import MPI
import sys

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if size != 4:
    if rank == 0:
        print("Kesalahan: Program ini harus dijalankan dengan 4 proses.")
        print("Gunakan perintah: mpiexec -n 4 python prak1.py")
    sys.exit()

if rank == 0:
    data = [10, 20, 30, 40]
else:
    data = None

recv_data = comm.scatter(data, root=0)

print(f"Rank {rank} menerima data: {recv_data}")