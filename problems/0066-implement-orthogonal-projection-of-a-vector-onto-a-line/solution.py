
def dot(a, b):
    """Multiply matching parts and add them up."""
    return sum(x * y for x, y in zip(a, b))

def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    vL = dot(v, L)
    ll = dot(L, L)
    if ll == 0 :
        raise ValueError("L must be a nonzero vector")
    tmp = vL / ll
    return [tmp * x for x in L]
    pass
