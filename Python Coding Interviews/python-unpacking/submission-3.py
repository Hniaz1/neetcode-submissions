from typing import List, Tuple


def sum_3_integers(triplet: List(h,w,d)) -> int:
    h,w,d = triplet
    return h+w+d

def compute_volume(box_dim: List(h,w,d)) -> int:
    h,w,d = box_dim
    return h*w*d


  

# do not modify below this line
print(sum_3_integers([1, 2, 3]))
print(sum_3_integers([4, 6, 2]))

print(compute_volume((1, 2, 3)))
print(compute_volume((3, 2, 1)))
print(compute_volume((3, 9, 7)))
