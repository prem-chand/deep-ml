def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    sum = 0
    for j in range(len(values)):
        sum+=values[j]
    return sum/(j+1)
    
