import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    # flattend = []
    # for i in range(len(a)):
    #     for j in range(len(a[0])):
    #         flattend.append(a[i][j])
    # ans = []
    # k=0
    # for i in range(len(flattend)//new_shape[1]):
    #     temp = []
    #     for j in range(new_shape[1]):
    #         temp.append(flattend[k])
    #         k = k+1
    #     ans.append(temp)
    # b = []
    # if ((len(a)*len(a[0])) != (new_shape[0]*new_shape[1])):
    #     return []
    # a = np.array(a).reshape(new_shape).tolist()

    try:
        ans = np.array(a).reshape(new_shape).tolist()
        return ans
    except ValueError:
        return []