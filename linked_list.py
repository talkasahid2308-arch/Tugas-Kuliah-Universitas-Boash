class node:
  def __init__(self, data):
    self.data = data
    self.next = none

class linkedlist:
  def __init__(self):
    self.head = none

# 1. Tambah
def tambah_data(self , data):
  new_node = node(data)
  if not self.head:
    self.head = new_node
    print(f"data {data} berhasil ditambahkan sebagai head.")
    return
  last = self.head
  while last.next:
    last = last.next
  last.next = new_node
  print(f"data {data} berhasil ditambahkan.")

# 2. Fitur penampilan data
def tampilankan_data(self):
  if not self.head:
    print("linked list kosong.")
    return
  current = self.head
  print("isi linked list: ", end="")
  while current:
    print(current.data, end=" -> ")
    current = current.next
  print("none")

# 3. fitur pencarian data
def cari_data(self, keyword):
  current = self.head
  posisi = 0
  while current:
    if current.data == keyword:
      print(f"data {keyword} ditemukan pada indeks ke-{posisi}.")
      return true
    current = current.next
    posisi += 1
  print(f"data {keyword} tidak ditemukan.")
  return false

# 4. fitur penghapus data
def hapus_data(self,keyword):
  current =self.head

# jika data yang ingin dihapus berada di node pertama
if current and current.data == keyword:
  self.head = current.next
  print(f"data {keyword} berhasil dihapus.")
  return

pref = none
while current and current.data != keyword:
  prev = current
  current = current.next

# jika data tidak di temukan
  if not current:
    print(f"data {keyword} berhasil dihapus.")

# jalan
if __name__ == "__main__":
  print("=== program linked list shahid talka ===")
  menu = linkedlist()

# tambah data
menu.tambah_data(10)
menu.tambah_data(20)
menu.tambah_data(30)
menu.tampilkan_data()
print("-" * 40)

# cari data
menu.cari_data(20)
menu.cari_data(99)
print("-" * 40)

# hapus data
menu.hapus_data(20)
menu.tampilkan_data
