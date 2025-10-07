import pandas as pd

def read_tasks(file_path):
    df = pd.read_excel(file_path)
    tasks = df.to_dict(orient='records')
    return tasks