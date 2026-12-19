def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    total = 1
    for i in factors:
        total = total * i
    return total**(1/len(factors))
