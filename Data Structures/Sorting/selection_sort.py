def selection_sort(items):
    n=len(items)
    for out in range(n-1):  # outer loop
        #find minimum between out+1 and n-1
        imin=out
        for i in range(out+1,n):	#inner loop
            if items[i]<items[imin]:
                imin=i #update	minimum index
                #swap
        items[out],items[imin]=items[imin],items[out]
        
list1 = [8, 2, 6, 9, 1]
print(list1)
selection_sort(list1)
print(list1)

a=[4,5,1,7,2,3,6]
print(a)
selection_sort(a)
print(a)
