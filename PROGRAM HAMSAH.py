def solve_knapsack(capacity, items):
    n = len(items)
    # Nama item, berat, nilai
    names = [i[0] for i in items]
    weights = [i[1] for i in items]
    values = [i[2] for i in items]

    # Membuat tabel DP (n+1 x capacity+1)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Membangun tabel DP
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                # Pilih maks antara: ambil barang ini ATAU tidak ambil
                dp[i][w] = max(values[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
            else:
                # Barang terlalu berat, ambil value dari baris sebelumnya
                dp[i][w] = dp[i-1][w]

    # Backtracking untuk menemukan barang apa saja yang dipilih
    selected_items = []
    total_value = dp[n][capacity]
    w = capacity
    
    for i in range(n, 0, -1):
        if total_value <= 0:
            break
        # Jika nilai berbeda dengan baris atasnya, berarti item i dipilih
        if total_value != dp[i-1][w]:
            selected_items.append(items[i-1])
            total_value -= values[i-1]
            w -= weights[i-1]

    return dp[n][capacity], selected_items

# --- DATA KASUS ---
# Kapasitas Gudang / Truk
KAPASITAS_MAKS = 25 

# Daftar Item: [Nama, Berat, Nilai]
data_barang = [
    ["Paket A", 4, 40],
    ["Paket B", 2, 20],
    ["Paket C", 8, 60],
    ["Paket D", 5, 45],
    ["Paket E", 1, 10],
    ["Paket F", 3, 25],
    ["Paket G", 7, 55],
    ["Paket H", 6, 40],
    ["Paket I", 2, 15],
    ["Paket J", 5, 48]
]

# Eksekusi Fungsi
max_profit, items_chosen = solve_knapsack(KAPASITAS_MAKS, data_barang)

# Hitung Total Berat Terpilih
total_weight = sum([item[1] for item in items_chosen])

# --- MENAMPILKAN HASIL ---
print("=== HASIL IMPLEMENTASI 0/1 KNAPSACK DP ===")
print(f"Kapasitas Maksimal: {KAPASITAS_MAKS} kg")
print("-" * 40)
print(f"Keuntungan Maksimum (Profit): Rp {max_profit} Ribu")
print(f"Total Berat Terpakai        : {total_weight} kg")
print("-" * 40)
print("Barang yang dipilih:")
for item in items_chosen:
    print(f"- {item[0]} (Berat: {item[1]}, Nilai: {item[2]})")