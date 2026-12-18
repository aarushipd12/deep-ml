def all_scores(movies, tastes):
    a = [0]*len(movies)
    a[0] = [0]*len(tastes)
    a = movies@tastes
    return a
    pass
