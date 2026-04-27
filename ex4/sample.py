def get_gini(groups, classes):
    total_samples = sum([len(group) for group in groups])
    gini = 0.0
    for group in groups:
        size = len(group)
        if size == 0: continue
        score = 0.0
        for class_val in classes:
            p = [row[-1] for row in group].count(class_val) / size
            score += p * p
        gini += (1.0 - score) * (size / total_samples)
    return gini

def get_root_node(dataset):
    class_values = list(set(row[-1] for row in dataset))
    best_index, best_value, best_score, best_groups = 999, 999, 999, None
    for index in range(len(dataset[]) - 1):
        for row in dataset:
            left, right = [],[]
            for r in dataset:
                if r[index] < row[index]: left.append(r)
                else: right.append(r)
            gini = get_gini([left, right], class_values)
            
            if gini < best_score:
                best_index, best_value, best_score = index, row[index], gini
                
    return {'index': best_index, 'value': best_value}
data = [[2.7, 2.5, 0], [1.4, 2.3, 0], [3.3, 4.4, 1], [1.3, 1.8, 0], [3.0, 3.0, 1]]
root = get_root_node(data)
print(f"Root Node splits on Feature Index {root['index']} at Value {root['value']}")















































