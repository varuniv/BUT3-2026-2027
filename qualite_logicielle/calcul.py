import math 
def cal_metrique(n1,n2,N1,N2):
    n = n1 + n2
    N = N1 + N2 
    V = N * math.log2(n)
    D = (n1/2) * (N2/n2)
    E = V * D 
    return n, N, V, D, E 


print(cal_metrique(6,8,8,13))