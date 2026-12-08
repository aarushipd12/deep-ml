def match(taste, movie):
    sum = 0
    for i in range(len(taste)):
        sum += taste[i]*movie[i]
    return sum
    pass
