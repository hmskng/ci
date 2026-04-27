import math
import csv

def get_stats(data):
    num_features = len(data[0])
    stats = []
    for col in range(num_features):
        col_vals = [row[col] for row in data]
        mean = sum(col_vals) / len(col_vals)
        std = math.sqrt(sum((x - mean)**2 for x in col_vals) / len(col_vals))
        stats.append({'min': min(col_vals), 'max': max(col_vals), 'mean': mean, 'std': std})
    return stats

def normalize(val, stat, mode):
    if mode == '1': # Min-Max
        return (val - stat['min']) / (stat['max'] - stat['min']) if stat['max'] != stat['min'] else 0
    if mode == '2': # Z-Score
        return (val - stat['mean']) / stat['std'] if stat['std'] != 0 else 0
    return val

def main():
    print("="*50)
    print(" KNN CLASSIFIER: NEIGHBOR ANALYSIS & PREDICTION")
    print("="*50)

    try:
        filename = input("Enter CSV filename: ")
        X_raw, y = [], []
        
        with open(filename, 'r') as f:
            reader = list(csv.reader(f))
            for row in reader:
                if not row: continue
                try:
                    X_raw.append([float(x) for x in row[:-1]])
                    y.append(row[-1].strip())
                except ValueError: continue

        # 1. Dataset Description
        num_samples = len(X_raw)
        num_features = len(X_raw[0])
        print(f"\n[1] DATASET SUMMARY:")
        print(f"Total Records: {num_samples} | Features per record: {num_features}")

        # 3. No. of records in each class
        print(f"\n[3] CLASS DISTRIBUTION:")
        class_counts = {cls: y.count(cls) for cls in set(y)}
        for cls, count in class_counts.items():
            print(f" - {cls}: {count} records")

        print("\nNormalization: 1. Min-Max | 2. Z-Score | 3. None")
        mode = input("Select: ")
        stats = get_stats(X_raw)
        
        # Normalize full training set
        X_norm = []
        for row in X_raw:
            X_norm.append([normalize(row[i], stats[i], mode) for i in range(num_features)])

        # 2. Get query point and calculate distances
        print(f"\n[2] Enter query point ({num_features} values):")
        query_raw = [float(x) for x in input(">>> ").split()]
        query_norm = [normalize(query_raw[i], stats[i], mode) for i in range(num_features)]

        p = float(input("\nEnter power 'p' (1=Manhattan, 2=Euclidean): ") or 2)
        
        # Calculate distances for all records
        all_neighbors = []
        for i in range(num_samples):
            dist = sum(abs(a - b)**p for a, b in zip(query_norm, X_norm[i]))**(1/p)
            all_neighbors.append({'features': X_raw[i], 'label': y[i], 'dist': dist})
        
        # Sort by distance to establish rank
        all_neighbors.sort(key=lambda x: x['dist'])

        # 4. Get K value
        k = int(input("\n[4] Enter K value: "))

        # 5. Display Table for K neighbors (Feature, Dist, Rank, Class)
        print(f"\n[5] TOP {k} NEIGHBOR ANALYSIS TABLE:")
        print(f"{'Rank':<6} | {'Features':<25} | {'Distance':<10} | {'Class'}")
        print("-" * 65)
        
        top_k = all_neighbors[:k]
        for i, n in enumerate(top_k, start=1):
            feat_str = ", ".join(map(str, n['features']))
            print(f"{i:<6} | {feat_str:<25} | {n['dist']:.4f}     | {n['label']}")

        # 6. Predict Class
        votes = [n['label'] for n in top_k]
        prediction = max(set(votes), key=votes.count)
        print(f"\n[6] FINAL PREDICTION for query {query_raw}:")
        print(f">>> {prediction} <<<")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

