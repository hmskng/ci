import math
import csv

def load_data(filename):
    X, y = [], []
    with open(filename, 'r') as f:
        for row in csv.reader(f):
            if not row: continue
            try:
                X.append([float(x) for x in row[:-1]])
                y.append(row[-1].strip())
            except ValueError: continue
    return X, y

def get_stats(data):
    stats = []
    for col in range(len(data[0])):
        col_vals = [row[col] for row in data]
        mean = sum(col_vals) / len(col_vals)
        std = math.sqrt(sum((x - mean)**2 for x in col_vals) / len(col_vals))
        stats.append({'min': min(col_vals), 'max': max(col_vals), 'mean': mean, 'std': std})
    return stats

def normalize_row(row, stats, mode):
    norm_row = []
    for i, val in enumerate(row):
        s = stats[i]
        if mode == '1': # Min-Max
            norm_row.append((val - s['min']) / (s['max'] - s['min']) if s['max'] != s['min'] else 0)
        elif mode == '2': # Z-Score
            norm_row.append((val - s['mean']) / s['std'] if s['std'] != 0 else 0)
        else: norm_row.append(val)
    return norm_row

def knn_classifier(X_norm, y, query_norm, k, p):
    
    results = []
    for i in range(len(X_norm)):
        dist = sum(abs(a - b)**p for a, b in zip(query_norm, X_norm[i]))**(1/p)
        results.append({'id': i+1, 'norm_feat': X_norm[i], 'label': y[i], 'dist': dist})
    
    
    sorted_neighbors = sorted(results, key=lambda x: x['dist'])
    for rank, item in enumerate(sorted_neighbors, 1):
        item['rank'] = rank
        
    
    top_k = sorted_neighbors[:k]
    votes = [n['label'] for n in top_k]
    prediction = max(set(votes), key=votes.count)
    
    return sorted_neighbors, prediction

def main():
    try:
        
        filename = input("Enter CSV filename: ")
        X_raw, y = load_data(filename)
        print(f"\n DATASET DESCRIPTION\nSamples: {len(X_raw)} | Features: {len(X_raw[0])}")
        for cls in set(y): print(f"{cls}: {y.count(cls)}")

        
        print("\n INPUT PARAMETERS")
        query_raw = [float(x) for x in input(f"Enter query ({len(X_raw[0])} values): ").split()]
        mode = input("Normalization (1:Min-Max, 2:Z-Score, 3:None): ")
        p = float(input("Power 'p': ") or 2)

        
        stats = get_stats(X_raw)
        q_norm = normalize_row(query_raw, stats, mode)
        X_norm = [normalize_row(row, stats, mode) for row in X_raw]

        
        all_results, prediction = knn_classifier(X_norm, y, q_norm, 1, p) # Dummy k=1 just to get all ranks

        
        print("\n3. NORMALIZED VALUES, DISTANCE AND RANK")
        print(f"{'ID':<4} | {'Normalized Features':<45} | {'Distance':<12} | {'Rank':<5}")
        print("-" * 75)
        
        for r in sorted(all_results, key=lambda x: x['id']):
            n_str = ", ".join([f"{v:.3f}" for v in r['norm_feat']])
            print(f"{r['id']:<4} | {n_str:<45} | {r['dist']:.5f}     | {r['rank']:<5}")

        
        k = int(input("\n4. ENTER K VALUE: "))
        top_k_results, final_pred = knn_classifier(X_norm, y, q_norm, k, p)
        
        print(f"\n TOP {k} NEIGHBORS")
        print(f"{'Rank':<6} | {'Original Features':<35} | {'Class'}")
        for item in top_k_results[:k]:
            orig_f = ", ".join(map(str, X_raw[item['id']-1]))
            print(f"{item['rank']:<6} | {orig_f:<35} | {item['label']}")

        
        print(f"\n FINAL PREDICTION: {final_pred}")

    except Exception as e: print(f"Error: {e}")

if __name__ == "__main__":
    main()

