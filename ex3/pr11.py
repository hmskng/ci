import math
import csv

def get_stats(data):
    num_cols = len(data[0])
    stats = []
    for col in range(num_cols):
        col_vals = [row[col] for row in data]
        mean = sum(col_vals) / len(col_vals)
        std = math.sqrt(sum((x - mean)**2 for x in col_vals) / len(col_vals))
        stats.append({
            'min': min(col_vals), 
            'max': max(col_vals), 
            'mean': mean, 
            'std': std
        })
    return stats

def normalize_data(data, stats, mode):
    for row in data:
        for col, s in enumerate(stats):
            if mode == '1': # Min-Max
                row[col] = (row[col] - s['min']) / (s['max'] - s['min']) if s['max'] != s['min'] else 0
            elif mode == '2': # Z-Score
                row[col] = (row[col] - s['mean']) / s['std'] if s['std'] != 0 else 0
    return data

def knn_predict(train_X, train_y, query_pt, k, p, weighted=False):
    distances = []

    for i in range(len(train_X)):
        dist = sum(abs(a - b)**p for a, b in zip(query_pt, train_X[i]))**(1/p)
        distances.append({'label': train_y[i], 'dist': dist})
    distances.sort(key=lambda x: x['dist'])
    top_k = distances[:k]
    
    print(f"\n--- Top {k} Neighbors ---")
    for i, n in enumerate(top_k):
        print(f"{i+1}. Label: {n['label']}, Distance: {n['dist']:.4f}")

    weights = {}
    for n in top_k:
        w = (1 / n['dist'] if n['dist'] != 0 else 1e10) if weighted else 1
        weights[n['label']] = weights.get(n['label'], 0) + w
    return max(weights, key=weights.get)

def main():
    try:
        filename = input("Enter CSV filename: ")
        X, y = [], []
        
        with open(filename, 'r') as f:
            reader = list(csv.reader(f))
            for i, row in enumerate(reader, start=1):
                if not row or len(row) < 2: continue 
                try:
                    X.append([float(x) for x in row[:-1]])
                    y.append(row[-1])
                except ValueError:
                    continue

        num_features = len(X[0])
        print(f"Loaded {len(X)} samples with {num_features} features.")

        print("\n1. Min-Max\n2. Z-Score\n3. None")
        norm_choice = input("Select Normalization: ")
        
        stats = get_stats(X)
        if norm_choice in ['1', '2']: 
            X = normalize_data(X, stats, norm_choice)

        print(f"\nEnter query point ({num_features} numbers separated by spaces):")
        print("Example: 6.2 2.8 5.0 1.9")
        query_input = input("Enter the Query input,(seperated by spaces)").split()
        
        if len(query_input) != num_features:
            print(f"Error: Expected {num_features} values, but got {len(query_input)}.")
            return
            
        query_pt = [float(x) for x in query_input]
        
        # Normalize the query point using the same stats
        if norm_choice == '1':
            query_pt = [(v - s['min']) / (s['max'] - s['min']) if s['max'] != s['min'] else 0 
                        for v, s in zip(query_pt, stats)]
        elif norm_choice == '2':
            query_pt = [(v - s['mean']) / s['std'] if s['std'] != 0 else 0 
                        for v, s in zip(query_pt, stats)]

        p = float(input("\nEnter power 'p' (1=Manhattan, 2=Euclidean): ") or 2)
        k = int(input("Enter K value: "))
        is_weighted = input("Use weighted voting? (y/n): ").lower() == 'y'

        result = knn_predict(X, y, query_pt, k, p, is_weighted)
        print(f"\n>>> FINAL PREDICTION: {result}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
