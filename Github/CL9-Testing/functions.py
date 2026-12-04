# YOUR CODE HERE
def get_most_common(dataset, column):
    
    most_common = dataset[column].value_counts()
    
    max_id = most_common.idxmax()
    max_val = most_common.max()
    
    return max_id, max_val