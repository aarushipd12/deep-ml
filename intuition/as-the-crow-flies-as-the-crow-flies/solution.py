def distance(a, b):
    s=0
    for i in range(len(a)):
        s += ((b[i] - a[i])**2)
    return s**0.5
    pass
