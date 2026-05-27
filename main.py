import random
import matplotlib.pyplot as plt

# DATA BARANG & KAPASITAS GUDANG

# Format: (Nama Barang, Keuntungan, Ukuran)
barang = [
    ("Barang1", 10, 5),
    ("Barang2", 40, 4),
    ("Barang3", 30, 6),
    ("Barang4", 50, 3),
    ("Barang5", 35, 7)
]

kapasitas_gudang = 15

# FUNGSI ALGORITMA GENETIKA

# 1. Inisialisasi Populasi
def inisialisasi_populasi(jumlah_populasi, jumlah_gen):
    populasi = []
    for i in range(jumlah_populasi):
        kromosom = [random.randint(0, 1) for _ in range(jumlah_gen)]
        populasi.append(kromosom)
    return populasi

# 2. Evaluasi Fitness
def hitung_fitness(kromosom, barang, kapasitas):
    total_keuntungan = 0
    total_ukuran = 0
    
    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_keuntungan += barang[i][1]
            total_ukuran += barang[i][2]
            
    if total_ukuran > kapasitas:
        return 0  # Penalti jika ukuran melebihi batas gudang
    else:
        return total_keuntungan

# 3. Seleksi: Tournament Selection (Karena Digit Pertama NIM = 1)
def tournament_selection(populasi, fitness_populasi, k=3):
    if len(populasi) < k:
        k = len(populasi)
        
    peserta_indices = random.sample(range(len(populasi)), k)
    peserta = [(populasi[i], fitness_populasi[i], i) for i in peserta_indices]
    peserta.sort(key=lambda x: x[1], reverse=True)
    
    return peserta[0][0], peserta[0][2]

# 4. Crossover: Uniform Crossover (Karena Digit Kedua NIM = 2)
def uniform_crossover(parent1, parent2):
    mask = [random.randint(0, 1) for _ in range(len(parent1))]
    anak1 = []
    anak2 = []
    
    for i in range(len(parent1)):
        if mask[i] == 0:
            anak1.append(parent1[i])
            anak2.append(parent2[i])
        else:
            anak1.append(parent2[i])
            anak2.append(parent1[i])
            
    return anak1, anak2

# 5. Mutasi: Swap Mutation (Karena 1 + 2 = 3)
def swap_mutation(kromosom):
    kromosom = list(kromosom)
    posisi1, posisi2 = random.sample(range(len(kromosom)), 2)
    kromosom[posisi1], kromosom[posisi2] = kromosom[posisi2], kromosom[posisi1]
    return kromosom

# PROSES UTAMA (MAIN LOOP)

def run_ga(jumlah_generasi, jumlah_populasi, prob_crossover, prob_mutasi, kapasitas):
    jumlah_gen = len(barang)
    populasi = inisialisasi_populasi(jumlah_populasi, jumlah_gen)
    
    best_fitness_list = []
    worst_fitness_list = []
    avg_fitness_list = []
    all_fitness = []
    
    best_individu = None
    best_fitness_overall = 0
    
    for generasi in range(jumlah_generasi):
        fitness_populasi = [hitung_fitness(ind, barang, kapasitas) for ind in populasi]
        
        best_fitness = max(fitness_populasi)
        worst_fitness = min(fitness_populasi)
        avg_fitness = sum(fitness_populasi) / len(fitness_populasi)
        
        best_fitness_list.append(best_fitness)
        worst_fitness_list.append(worst_fitness)
        avg_fitness_list.append(avg_fitness)
        all_fitness.append(fitness_populasi.copy())
        
        if best_fitness > best_fitness_overall:
            best_fitness_overall = best_fitness
            index_best = fitness_populasi.index(best_fitness)
            best_individu = populasi[index_best]
            
        new_populasi = []
        used_indices = []
        
        while len(new_populasi) < jumlah_populasi:
            # Menggunakan Tournament Selection
            parent1, idx1 = tournament_selection(populasi, fitness_populasi)
            used_indices.append(idx1)
            
            available_indices = [i for i in range(len(populasi)) if i not in used_indices]
            if not available_indices:
                used_indices = [idx1]
                available_indices = [i for i in range(len(populasi)) if i != idx1]
                
            parent2, idx2 = tournament_selection(
                [populasi[i] for i in available_indices], 
                [fitness_populasi[i] for i in available_indices]
            )
            used_indices.append(available_indices[idx2])
            
            # Menggunakan Uniform Crossover
            if random.random() < prob_crossover:
                anak1, anak2 = uniform_crossover(parent1, parent2)
            else:
                anak1, anak2 = parent1[:], parent2[:]
                
            # Menggunakan Swap Mutation
            if random.random() < prob_mutasi:
                anak1 = swap_mutation(anak1)
            if random.random() < prob_mutasi:
                anak2 = swap_mutation(anak2)
                
            new_populasi.extend([anak1, anak2])
            
        populasi = new_populasi[:jumlah_populasi]
        
    # --- VISUALISASI ---
    plt.figure(figsize=(12, 7))
    for i in range(jumlah_generasi):
        x = [i + 1] * len(all_fitness[i])
        y = all_fitness[i]
        plt.scatter(x, y, color='gray', alpha=0.2)
        
    plt.plot(range(1, jumlah_generasi + 1), best_fitness_list, color='blue', label='Fitness Tertinggi')
    plt.plot(range(1, jumlah_generasi + 1), worst_fitness_list, color='yellow', label='Fitness Terendah')
    plt.plot(range(1, jumlah_generasi + 1), avg_fitness_list, color='red', label='Fitness Rata-rata')
    
    plt.title('Perkembangan Nilai Fitness - Studi Kasus Toko (NIM: H1D024012)')
    plt.xlabel('Generasi')
    plt.ylabel('Nilai Fitness (Keuntungan)')
    plt.legend()
    plt.grid(True)
    plt.show()
    
    # --- HASIL AKHIR ---
    selected_items = [barang[i][0] for i in range(len(best_individu)) if best_individu[i] == 1]
    selected_value = hitung_fitness(best_individu, barang, kapasitas)
    selected_weight = sum([barang[i][2] for i in range(len(best_individu)) if best_individu[i] == 1])
    
    print("="*40)
    print(f"Kromosom Terbaik     : {best_individu}")
    print(f"Total Keuntungan     : {selected_value}")
    print(f"Total Ukuran Gudang  : {selected_weight} / {kapasitas}")
    print("Barang Terpilih      :")
    for item in selected_items:
        print(f"- {item}")
    print("="*40)

# Jalankan Algoritma
if __name__ == '__main__':
    run_ga(
        jumlah_generasi=50,
        jumlah_populasi=20,
        prob_crossover=0.8,
        prob_mutasi=0.1,
        kapasitas=kapasitas_gudang
    )