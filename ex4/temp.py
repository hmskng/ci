import math
import csv

def safe_log2(x):
    return math.log(x, 2) if x > 0 else 0.0

def entropy_from_counts(counts):
    total = sum(counts)
    if total == 0: return 0.0, "0"
    
    ent = 0.0
    parts = []
    for c in counts:
        if c > 0:
            p = c / total
            ent += -p * safe_log2(p)
            parts.append(f"-({c}/{total})log2({c}/{total})")
    
    formula = " + ".join(parts) if parts else "0"
    return ent, formula

def handle_manual_input():
    print("\n--- Manual Distribution Entropy ---")
    user_input = input("Enter counts separated by commas : ")
    try:
        # Converts "5,5" into [5.0, 5.0]
        counts = [float(x.strip()) for x in user_input.split(",")]
        h, form = entropy_from_counts(counts)
        print(f"\nResults for Distribution {counts}:")
        print(f"Entropy H = {h:.4f}")
        print(f"Formula: {form}\n")
    except ValueError:
        print("Error: Please enter numbers separated by commas.")

def load_csv(filename):
    data = []
    try:
        with open(filename, "r") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            for row in reader:
                data.append(row)
        return data, headers[:-1], headers[-1]
    except Exception as e:
        print(f"Error reading file: {e}")
        return None, None, None

# ... [Keep unique_values, split_by_value, and step_by_step_report from previous code] ...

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
    # Re-using the entropy logic
    label_counts_dict = {}
    for row in rows:
        y = row[target]
        label_counts_dict[y] = label_counts_dict.get(y, 0) + 1
    
    H_S, formula_S = entropy_from_counts(list(label_counts_dict.values()))
    labels_sorted = sorted(label_counts_dict.keys())

    print(f"\nTotal Dataset Size: {n}")
    print(f"System Entropy H(S): {H_S:.4f}")
    print(f"Formula: {formula_S}")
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
            
            # Calculate counts for this subset
            sub_counts = {}
            for row in subset:
                y = row[target]
                sub_counts[y] = sub_counts.get(y, 0) + 1
            
            H_v, form_v = entropy_from_counts([sub_counts.get(L, 0) for L in labels_sorted])
            H_after += (n_v / n) * H_v
            
            row_counts = " | ".join([f"{sub_counts.get(L,0):<5}" for L in labels_sorted])
            print(f"{v:<12} | {row_counts} | {n_v}")
            subset_details.append((v, H_v, form_v))

        print("-" * len(header))
        for v, H_v, form_v in subset_details:
            print(f"H({v}): {H_v:.4f}  => {form_v}")

        IG = H_S - H_after
        print(f"\nWeighted Entropy H(S|{attr}) = {H_after:.4f}")
        print(f"Information Gain IG({attr}) = {IG:.4f}")
        ig_results.append((attr, IG))

if __name__ == "__main__":
    print("1. Enter Manual Distribution ")
    print("2. Load CSV File")
    choice = input("Select an option (1/2): ")
    
    if choice == '1':
        handle_manual_input()
    elif choice == '2':
        filename = input("Enter CSV filename: ").strip()
        data, attrs, target = load_csv(filename)
        if data:
            step_by_step_report(data, attrs, target)
    else:
        print("Invalid choice.")

