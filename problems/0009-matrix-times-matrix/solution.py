def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    traspose_of_b = list(zip(*b))
    c=[]
    if len(a[0]) != len(b):
        return -1
    else:
        c = [[ sum(x*y for x,y in zip(column,row)) for column in traspose_of_b] for row in a]     
    return c