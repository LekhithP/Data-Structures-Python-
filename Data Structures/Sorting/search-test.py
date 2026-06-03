import random
import time
def sequentialSearch(alist,item):
    pos=0
    found=False
    while pos<len(alist) and not found:
        if alist[pos]==item:
            found=True
        else:
            pos=pos+1
    return found
def binSearch(mylist,x):
    mylist.sort()
    lower=0
    upper=len(mylist)-1
    while lower<=upper:
        mid=lower+(upper-lower)//2
        if mylist[mid]==x:
            return True
        elif mylist[mid]<x:
            lower=mid+1
        else:
            upper=mid-1
    return False
list_sizes=[100000,1000000,10000000]
search=random.randint(1,10000000)
for size in list_sizes:
    sequential=0
    binary=0
    sort=0
    for x in range(10):
        list=[]
    for x in range(size):
        list.append(random.randint(1,10000000))
    sortstart=time.time()
    list.sort()
    sortend=time.time()
    sorttime=sortend-sortstart
    sort+=sorttime
    sequential_search_start_time=time.time()
    sequentialresult=sequentialSearch(list,search)
    sequential_search_end_time=time.time()
    sequentialsearch=sequential_search_end_time-sequential_search_start_time
    sequential+=sequentialsearch
    binary_search_start_time=time.time()
    binaryresult=binSearch(list,search)
    binary_search_end_time=time.time()
    binarysearch=binary_search_end_time-binary_search_start_time
    binary+=binarysearch
    avgsequential=sequential/10
    avgbinary=binary/10
    avgsort=sort/10
    print(f"List size:{size}")
    print(f"Average time taken by linear search:{avgsequential:.4f} seconds")
    print(f"Average time taken by binary search:{avgbinary:.4f} seconds")
    print(f"Average time taken to sort binary search:{avgsort:.4f} seconds")
    print("\n")