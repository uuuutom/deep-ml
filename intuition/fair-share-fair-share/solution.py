def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    ans = 0
    for i in values:
        ans = ans + i
    return ans/len(values)
