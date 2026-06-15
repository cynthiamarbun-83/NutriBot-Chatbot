import sqlite3

def init_db():
    # Menghubungkan ke database (jika belum ada, file nutribot.db akan otomatis terbuat)
    conn = sqlite3.connect('nutribot.db')
    cursor = conn.cursor()
    
    # 1. Membuat Tabel Pengguna (Profile)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            berat_badan REAL,
            tinggi_badan REAL,
            target_kalori REAL
        )
    ''')
    
    # 2. Membuat Tabel Log Konsumsi Kalori Harian
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kalori_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_makanan TEXT NOT NULL,
            jumlah_kalori REAL NOT NULL,
            tanggal TEXT DEFAULT CURRENT_DATE
        )
    ''')
    
    conn.commit()
    conn.close()

def tambah_user(nama, bb, tb, target_kalori):
    conn = sqlite3.connect('nutribot.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (nama, berat_badan, tinggi_badan, target_kalori) VALUES (?, ?, ?, ?)', 
                   (nama, bb, tb, target_kalori))
    conn.commit()
    conn.close()

def tambah_log_makan(makanan, kalori):
    conn = sqlite3.connect('nutribot.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO kalori_log (nama_makanan, jumlah_kalori) VALUES (?, ?)', (makanan, kalori))
    conn.commit()
    conn.close()

def ambil_total_kalori_hari_ini():
    conn = sqlite3.connect('nutribot.db')
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(jumlah_kalori) FROM kalori_log WHERE tanggal = CURRENT_DATE")
    total = cursor.fetchone()[0]
    conn.close()
    return total if total else 0