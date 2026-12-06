import pandas as pd 

def dot_product(x,y):
    x = pd.Series(x)
    y = pd.Series(y)

    return float(x.dot(y))