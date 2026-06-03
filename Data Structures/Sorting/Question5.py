import sys
sys.setrecursionlimit(10**6)
def merge2List(alist,lefthalf,righthalf,i,j,pos):
    comparison=0
    while i<len(lefthalf) and j<len(righthalf):
        if lefthalf[i]<righthalf[j]:
            alist[pos]=righthalf[j]
            j+=1
        else:
            alist[pos]=lefthalf[i]
            i+=1
        comparison+=1
        pos+=1
    while i<len(lefthalf):
        alist[pos]=lefthalf[i]
        i=i+1
        pos+=1
    while j<len(righthalf):
        alist[pos]=righthalf[j]
        j=j+1
        pos+=1
    return comparison
def mergeSort_3_way(alist):
    if len(alist)<=1:
        return 0
    comparison=0
    split=len(alist)//3
    lefthalf=alist[:split]
    midhalf=alist[split:2*split]
    righthalf=alist[2*split:]
    comparison+=mergeSort_3_way(lefthalf)
    comparison+=mergeSort_3_way(midhalf)
    comparison+=mergeSort_3_way(righthalf)
    merge2List(alist,lefthalf,midhalf,0,0,0)
    return comparison+len(alist)
arr=[5,10,9,6,8,3,1,4,2,7]
comparisons=mergeSort_3_way(arr)
print(arr)