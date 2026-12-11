def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    out=[]
    if len(a[0]) == len(b):
        for row in a:
            temp=0
            for val_row,vec_comp in zip(row,b):
                temp += val_row*vec_comp
            out.append(temp)

    else:
        return -1 
    return(out)