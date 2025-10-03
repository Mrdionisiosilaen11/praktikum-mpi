# Nama Lengkap: [Dionisio Silaen]
# NPM         : [237006011]
# Kelas       : [A]

from mpi4py import MPI
import sys

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if size != 4:
    if rank == 0:
        print("Kesalahan: Jalankan dengan 4 proses.")
    sys.exit()

data_awal = [5, 10, 15, 20] if rank == 0 else None

data_diterima = comm.scatter(data_awal, root=0)

hasil_lokal = 2 * data_diterima

hasil_terkumpul = comm.gather(hasil_lokal, root=0)

if rank == 0:
    print(f"Data awal        : {data_awal}")
    print(f"x2 per-proses    : {hasil_terkumpul}")
    
    total_akhir = sum(hasil_terkumpul)
    
    print(f"Total akhir      : {total_akhir}")