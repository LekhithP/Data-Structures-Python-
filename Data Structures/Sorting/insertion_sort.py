def insertion_sort(items):
    n=len(items)
    for out in range(1,n):	#outer loop
        temp=items[out]	#select key/pivot
        i=out
        while i>0 and items[i-1]>temp:
            items[i]=items[i-1] #shift key
            i=i-1
        items[i]=temp #insertion

list1 = [8, 2, 6, 9, 1]
print(list1)
insertion_sort(list1)
print(list1)

a=[4,5,1,7,2,3,6]
print(a)
insertion_sort(a)
print(a)
