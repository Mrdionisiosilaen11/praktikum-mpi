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


if rank == 0:
    input_data_awal = [2, 4, 6, 8]
    data_untuk_disebar = input_data_awal
else:
    data_untuk_disebar = None

data_diterima = comm.scatter(data_untuk_disebar, root=0)

hasil_lokal = data_diterima * data_diterima

hasil_terkumpul = comm.gather(hasil_lokal, root=0)

if rank == 0:
    print(f"Input Awal : {input_data_awal}")
    print(f"Output Akhir (Kuadrat): {hasil_terkumpul}")