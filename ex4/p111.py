import math

def safe_log2(x):
    return math.log(x, 2) if x > 0 else 0.0

def entropy(rows, target):
    label_counts = {}
    for row in rows:
        y = row[target]
        label_counts[y] = label_counts.get(y, 0) + 1
    total = len(rows)
    H = 0.0
    formula_parts = []
    for c in label_counts.values():
        p = c / total
        H += -p * safe_log2(p)
        formula_parts.append(f"-({c}/{total})log2({c}/{total})")
    formula_str = " + ".join(formula_parts) if formula_parts else "0"
    return H, label_counts, formula_str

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
    H_S, label_counts, formula_S = entropy(rows, target)
    labels_sorted = sorted(label_counts.keys())

    print(f"\nTotal Dataset Size: {n}")
    print(f"System Entropy H(S): {H_S:.4f}")
    print(f"{formula_S}")
    print("-" * 70)

    ig_results = []

    for attr in attributes:
        print(f"\nEvaluating Attribute: {attr}")
        groups = split_by_value(rows, attr)
        H_after = 0.0

        header = f"{'Value':<12} | " + " | ".join([f"{L:<5}" for L in labels_sorted]) + " | Total"
        print(header)
        print("-" * len(header))

        subset_details = []
        for v in unique_values(rows, attr):
            subset = groups[v]
            n_v = len(subset)
            H_v, counts_v, form_v = entropy(subset, target)
            H_after += (n_v / n) * H_v

            row_counts = " | ".join([f"{counts_v.get(L,0):<5}" for L in labels_sorted])
            print(f"{v:<12} | {row_counts} | {n_v}")
            
            # Store details to print below the table
            subset_details.append((v, H_v, form_v))

        print("-" * len(header))
        
        # Print calculations below the table
        for v, H_v, form_v in subset_details:
            print(f"H({v}): {H_v:.4f}  => {form_v}")

        IG = H_S - H_after
        print(f"\nWeighted Entropy H(S|{attr}) = {H_after:.4f}")
        print(f"Information Gain IG({attr}) = {H_S:.4f} - {H_after:.4f} = {IG:.4f}")
        print("-" * 70)
        ig_results.append((attr, IG))

    print("\n" + "=" * 45)
    print(f"{'Attribute':<20} | {'Information Gain':<15}")
    print("-" * 45)
    for attr, IG in ig_results:
        print(f"{attr:<20} | {IG:.4f}")

    best_attr, best_IG = max(ig_results, key=lambda x: x[1])
    print("-" * 45)
    print(f"BEST SPLIT (ROOT): {best_attr}")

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

