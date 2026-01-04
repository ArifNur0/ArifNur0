import json
import os

def load_data(filename):
    """Membaca data dari file JSON."""
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' tidak ditemukan.")
        return None
    
    try:
        with open(filename, "r") as file:
            data = json.load(file)
        return data
    except json.JSONDecodeError:
        print(f"Error: File '{filename}' tidak valid atau rusak.")
        return None

def save_data(filename, data):
    """Menyimpan data ke file JSON."""
    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
        print(f"Data berhasil disimpan ke '{filename}'.")
    except Exception as e:
        print(f"Error saat menyimpan file: {e}")

def main():
    nama_file = "data_mahasiswa.json"
    
    # 1. Membaca Data (Read)
    print(f"--- Membaca File {nama_file} ---")
    data_mahasiswa = load_data(nama_file)
    
    if data_mahasiswa:
        print("Data saat ini:")
        print(json.dumps(data_mahasiswa, indent=4))
        print("\n")
        
        # 2. Memanipulasi Data (Update)
        print("--- Memodifikasi Data ---")
        # Contoh: Menambah umur, menambah hobi baru
        data_mahasiswa["umur"] += 1
        data_mahasiswa["hobi"].append("Berwisata")
        print(f"Umur baru: {data_mahasiswa['umur']}")
        print(f"Hobi bertambah: {data_mahasiswa['hobi']}")
        print("\n")
        
        # 3. Menyimpan Data Kembali (Write)
        print("--- Menyimpan Perubahan ---")
        save_data(nama_file, data_mahasiswa)

if __name__ == "__main__":
    main()
