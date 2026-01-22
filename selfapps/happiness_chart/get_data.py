import pandas as pd

def get_data(data1, data2):
    df = pd.read_csv("happy.csv")
    field_map = {
        "GDP": "gdp",
        "Happiness": "happiness",
        "Generosity": "generosity"
    }
    x_array = df[field_map[data1]]
    y_array = df[field_map[data2]]
    return list(x_array), list(y_array)

if __name__ == "__main__":
    d1, d2 = get_data("GDP", "Happiness")
    print(d1)
