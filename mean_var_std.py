import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    list_matric = np.array(list).reshape(3,3)


    return {
        'mean': [np.mean(list_matric,axis=0).tolist(), np.mean(list_matric,axis=1).tolist(), np.mean(list_matric)],
        'variance': [np.var(list_matric,axis=0).tolist(),  np.var(list_matric,axis=1).tolist(), np.var(list_matric)],
        'standard deviation': [np.std(list_matric,axis=0).tolist(), np.std(list_matric,axis=1).tolist(), np.std(list_matric)],
        'max': [np.max(list_matric,axis=0).tolist(),  np.max(list_matric,axis=1).tolist(), np.max(list_matric)],
        'min': [np.min(list_matric,axis=0).tolist(),  np.min(list_matric,axis=1).tolist(), np.min(list_matric)],
        'sum': [np.sum(list_matric,axis=0).tolist(),  np.sum(list_matric,axis=1).tolist(), np.sum(list_matric)]
    }