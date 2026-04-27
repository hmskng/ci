import math
import csv

def get_stats(data):
    num_f = len(data[0])
    stats = []
    for col in range(num_f):
        col_vals = [row[col] for row in data]
        mean = sum(col_vals) / len(col_vals)
        std = math.sqrt(sum((x - mean)**2 for x in col_vals) / len(col_vals))
        stats.append({'min': min(col_vals), 'max': max(col_vals), 'mean': mean, 'std': std})
    return stats

def normalize_val(val, stat, mode):
    if mode == '1': # Min-Max
        return (val - stat['min']) / (stat['max'] - stat['min']) if stat['max'] != stat['min'] else 0
    if mode == '2': # Z-Score
        return (val - stat['mean']) / stat['std'] if stat['std'] != 0 else 0
    return val

def main():
    try:
        filename = input("Enter CSV filename: ")
        X_raw, y = [], []
        with open(filename, 'r') as f:
            for row in csv.reader(f):
                if not row: continue
                try:
                    X_raw.append([float(x) for x in row[:-1]])
                    y.append(row[-1].strip())
                except ValueError: continue

        
        print("\n" + "="*30)
        print("1. DATASET DESCRIPTION")
        print("="*30)
        print(f"Total Records    : {len(X_raw)}")
        print(f"Total Features   : {len(X_raw[0])}")
        print("Class Counts     :")
        for cls in set(y):
            print(f" - {cls}: {y.count(cls)}")

        # 2. Get Query Value
        print("\n" + "="*30)
        print("2. INPUT PARAMETERS")
        print("="*30)
        query_raw = [float(x) for x in input(f"Enter query point ({len(X_raw[0])} values): ").split()]
        norm_mode = input("Select Normalization (1: Min-Max, 2: Z-Score, 3: None): ")
        p_val = float(input("Enter power value 'p' (e.g., 2 for Euclidean): ") or 2)

        # Processing Distances and Ranks
        stats = get_stats(X_raw)
        q_norm = [normalize_val(query_raw[i], stats[i], norm_mode) for i in range(len(query_raw))]
        
        results = []
        for i in range(len(X_raw)):
            row_norm = [normalize_val(X_raw[i][j], stats[j], norm_mode) for j in range(len(X_raw[0]))]
            dist = sum(abs(a - b)**p_val for a, b in zip(q_norm, row_norm))**(1/p_val)
            results.append({'features': X_raw[i], 'label': y[i], 'dist': dist, 'id': i})

        # Pre-calculate ranks
        sorted_by_dist = sorted(results, key=lambda x: x['dist'])
        for rank, item in enumerate(sorted_by_dist, 1):
            results[item['id']]['rank'] = rank

        # 3. Display Feature Value, Distance, and Rank (Original Order)
        print("\n" + "="*75)
        print("3. FEATURE DISTANCE AND RANK (FULL DATASET)")
        print("="*75)
        print(f"{'ID':<4} | {'Features':<25} | {'Distance':<12} | {'Rank':<5}")
        print("-" * 75)
        for res in results:
            f_str = ", ".join(map(str, res['features']))
            print(f"{res['id']+1:<4} | {f_str:<25} | {res['dist']:.6f}     | {res['rank']:<5}")

        # 4. Get K Value
        print("\n" + "="*30)
        k_val = int(input("4. ENTER K VALUE: "))
        print("="*30)

        # 5. Display Top K in Ascending Order of Rank
        print("\n" + "="*75)
        print(f"5. TOP {k_val} NEIGHBORS (ASCENDING RANK)")
        print("="*75)
        print(f"{'Rank':<6} | {'Features':<25} | {'Class'}")
        print("-" * 75)
        top_k = sorted_by_dist[:k_val]
        for item in top_k:
            f_str = ", ".join(map(str, item['features']))
            print(f"{item['rank']:<6} | {f_str:<25} | {item['label']}")

        # 6. Predict Class
        print("\n" + "="*30)
        print("6. FINAL PREDICTION")
        print("="*30)
        votes = [n['label'] for n in top_k]
        prediction = max(set(votes), key=votes.count)
        print(f"QUERY       : {query_raw}")
        print(f"PREDICTION  : {prediction}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

