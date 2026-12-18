def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    # ans = 0
    # for i in salaries:
    #     ans = ans + i
    # ans = ans - salaries[len(salaries)-1]
    # return ans/len(salaries)
    salaries.sort()
    mid = len(salaries) // 2

    if len(salaries) % 2 != 0:
        return salaries[mid]
    else:
        return (salaries[mid - 1] + salaries[mid]) / 2
