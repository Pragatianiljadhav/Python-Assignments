import sys

R = 66
print( sys.getsizeof(R))        #28 may vary

S = 77.77
print(sys.getsizeof(S))         #24

T = [8,9,10]
print(sys.getsizeof(T))         #88