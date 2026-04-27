import math
def log2(x):
    return math.log(x,2)
def entropy(rows, target):
    for row in rows:
        y=row[target]
        label_count[y]+=1
    total=len(rows)
    h=0.0
    probs=[]
    for c in label_count.values():
        p=c/total
        probs.append(p)
        h+=-p*log2(p)
    return H,label_counts,probs
def unique_values(row,attr):
    seen=set()
    vals=[]
    for row in rows:
        v=row[attr]
        if v not in seen:
            seen.add(v)
def grain():
    H_parent,C_C, prob= entropy(row,target)
    groups=split_by_value(rows,attr)
    total=len(row)
    H_after=0.0
        for subset in groups.values():
            h_y,i,j=entropy(subset,target)
            h_afte+=(len(subset)())
