import math

def safe_log2(x: float) -> float:
    return math.log(x, 2) if x > 0 else 0.0

def entropy(rows, target):
    label_counts = {}
    for row in rows:
        y = row[target]
        label_counts[y] = label_counts.get(y, 0) + 1
    total = len(rows)
    H = 0.0
    for c in label_counts.values():
        p = c / total
        H += -p * safe_log2(p)
    return H, label_counts

def unique_values(rows, attr):
    seen = set()
    vals = []
    for row in rows:
        v = row[attr]
        if v not in seen:
            seen.add(v)
            vals.append(v)
    return vals

def split_by_value(rows, attr):
    groups = {}
    for row in rows:
        v = row[attr]
        groups.setdefault(v, []).append(row)
    return groups

def step_by_step_report(rows, attributes, target):
    n = len(rows)
    H_S, label_counts = entropy(rows, target)
    labels_sorted = sorted(label_counts.keys())

    print(f"\nTotal examples: {n}")
    print(f"Initial Entropy H(S): {H_S:.4f}")
    print("-" * 60)

    ig_results = []

    for attr in attributes:
        print(f"\nEvaluating Attribute: {attr}")
        groups = split_by_value(rows, attr)
        H_after = 0.0
        
        print(f"{'Value':<12} | {'Count':<6} | {'Entropy':<10} | {'Class Counts'}")
        print("-" * 50)

        for v in unique_values(rows, attr):
            subset = groups[v]
            n_v = len(subset)
            H_v, counts_v = entropy(subset, target)
            H_after += (n_v / n) * H_v
            


            counts_str = ", ".join([f"{L}:{counts_v.get(L,0)}" for L in labels_sorted])
            print(f"{v:<12} | {n_v:<6} | {H_v:<10.4f} | {counts_str}")

        IG = H_S - H_after
        print("-" * 50)
        print(f"Weighted Entropy H(S|{attr}): {H_after:.4f}")
        print(f"Information Gain IG({attr}): {IG:.4f}\n")
        ig_results.append((attr, IG))

    print("=" * 40)
    print(f"{'Attribute':<15} | {'Information Gain':<10}")
    print("-" * 40)
    for attr, IG in ig_results:
        print(f"{attr:<15} | {IG:.4f}")

    best_attr, best_IG = max(ig_results, key=lambda x: x[1])
    print("-" * 40)
    print(f"ROOT NODE: {best_attr} ({best_IG:.4f})")

def loads_dataset_from_txt(filename):
    data = []
    with open(filename, "r") as f:
        lines = [line.strip() for line in f if line.strip()]
    
    headers = lines[0].split(",")
    for line in lines[1:]:
        values = line.split(",")
        if len(values) == len(headers):
            data.append(dict(zip(headers, values)))
    return data, headers[:-1], headers[-1]

if __name__ == "__main__":
    filename = input("Enter dataset filename: ").strip()
    try:
        data, attributes, target = loads_dataset_from_txt(filename)
        if not data:
            print("Error: No data found.")
        else:
            step_by_step_report(data, attributes, target)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")

