def scores(movies, taste):
    score = [0]*len(movies)
    for i in range(len(movies)):
        for j in range(len(taste)):
            score[i] += movies[i][j]*taste[j] 
    return score
    pass
