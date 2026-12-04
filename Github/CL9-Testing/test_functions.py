# YOUR CODE HERE
import pandas as pd
from functions import get_most_common

def test_get_most_common():

    dummy_data = {
        'fruit' : ['apple', 'banana', 'apple', 'orange', 'apple', 'pineapple'],
        'count' : [10, 20, 10, 30, 20, 20]
    }
    df = pd.DataFrame(dummy_data)
    
    assert get_most_common(df, 'fruit') == ('apple', 3)
    assert get_most_common(df, 'count') == (20, 3)

    value, frequency = get_most_common(df, 'fruit')
    assert isinstance(value, str)
    assert frequency == 3

    print('Function is good!')