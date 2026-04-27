import math
import csv


def min_max_normalize(data):
    num_cols = len(data[0])
    for col in range(num_cols):
        col_vals = [row[col] for row in data]
        low, high = min(col_vals), max(col_vals)
        for row in data:
            row[col] = (row[col] - low) / (high - low) if high != low else 0
    return data

def z_score_normalize(data):
    num_cols = len(data[0])
    for col in range(num_cols):
        col_vals = [row[col] for row in data]
        mean = sum(col_vals) / len(col_vals)
        std = math.sqrt(sum((x - mean)**2 for x in col_vals) / len(col_vals))
        for row in data:
            row[col] = (row[col] - mean) / std if std != 0 else 0
    return data


def knn_predict(train_X, train_y, test_pt, k, p, weighted=False):
    distances = []
    for i in range(len(train_X)):
      
        dist = sum(abs(a - b)**p for a, b in zip(test_pt, train_X[i]))**(1/p)
        distances.append({'label': train_y[i], 'dist': dist})
    
    
    distances.sort(key=lambda x: x['dist'])
    top_k = distances[:k]
    
    print(f"\n Top {k} Neighbors:")
    for i, n in enumerate(top_k):
        print(f" {i+1}. Label: {n['label']}, Distance: {n['dist']:.4f}")

    if not weighted:
        
        labels = [n['label'] for n in top_k]
        return max(set(labels), key=labels.count)
    else:
        
        weights = {}
        for n in top_k:
            w = 1 / n['dist'] if n['dist'] != 0 else 1e10
            weights[n['label']] = weights.get(n['label'], 0) + w
        return max(weights, key=weights.get)

def main():
    try:
        filename = input("Enter CSV filename: ")
        with open(filename, 'r') as f:
            reader = list(csv.reader(f))
            header, rows = reader[0], reader[1:]
            X = [[float(x) for x in row[:-1]] for row in rows]
            y = [row[-1] for row in rows]

        print("\n1. Min-Max\n2. Z-Score\n3. None")
        norm_choice = input("Select Normalization: ")
        if norm_choice == '1': X = min_max_normalize(X)
        elif norm_choice == '2': X = z_score_normalize(X)
        
        print("\n--- Normalized Data (First 3 rows) ---")
        for i in range(min(3, len(X))): print(X[i])

        p = float(input("\nEnter power value 'p' (1=Manhattan, 2=Euclidean): ") or 2)
        k = int(input("Enter K value: "))
        
        print("\n1. Unweighted (Majority Vote)\n2. Weighted (Inverse Distance)")
        is_weighted = input("Select Mode: ") == '2'

        test_idx = int(input(f"\nEnter Row Index to test (0-{len(X)-1}): "))
        prediction = knn_predict(X, y, X[test_idx], k, p, is_weighted)
        
        print(f"\n>>> FINAL PREDICTION: {prediction}")
        print(f">>> ACTUAL LABEL: {y[test_idx]}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

